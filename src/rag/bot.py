# Der Wissensbot: sucht passende Gesetzesstellen und lässt Claude daraus eine Antwort mit Quellen formulieren.
import chromadb
from anthropic import Anthropic
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
from dotenv import load_dotenv

load_dotenv()   # API-Key aus .env laden

MODELL_EMBEDDING = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
MODELL_CLAUDE = "claude-haiku-5-5"   # schnell und günstig
ANZAHL_TREFFER = 5                   # so viele Gesetzesstellen bekommt Claude

# Die "Spielregeln" für Claude
ANWEISUNG = """Du bist ein Assistent für den EU AI Act und die DSGVO.
Beantworte die Frage NUR mit den Gesetzesstellen, die dir unten mitgegeben werden.
Nenne zu jeder Aussage die Quelle in eckigen Klammern, z. B. [AI Act, Artikel 5].
Wenn die Gesetzesstellen die Frage nicht beantworten, sag ehrlich:
"Dazu finde ich in den vorliegenden Gesetzestexten keine Grundlage."
Antworte in der Sprache der Frage, klar und verständlich. Dies ist keine Rechtsberatung."""

# Werkzeuge einmal vorbereiten
sammlung = chromadb.PersistentClient(path="data/chroma").get_collection(
    name="gesetze",
    embedding_function=SentenceTransformerEmbeddingFunction(model_name=MODELL_EMBEDDING),
)
claude = Anthropic()


def suchen(frage):
    """Schritt R (Retrieval): die passendsten Gesetzesstellen finden."""
    ergebnis = sammlung.query(query_texts=[frage], n_results=ANZAHL_TREFFER)
    stellen = []
    for text, etikett in zip(ergebnis["documents"][0], ergebnis["metadatas"][0]):
        quelle = f"{etikett['gesetz']}, {etikett['abschnitt']} ({etikett['titel']})"
        stellen.append(f"--- Quelle: {quelle} ---\n{text}")
    return "\n\n".join(stellen)


def antworten(frage):
    """Schritt G (Generation): Claude formuliert die Antwort aus den gefundenen Stellen."""
    kontext = suchen(frage)
    antwort = claude.messages.create(
        model=MODELL_CLAUDE,
        max_tokens=16000,                                   # <-- mehr Platz fürs Nachdenken + Antworten
        system=ANWEISUNG,
        messages=[{"role": "user", "content": f"Gesetzesstellen:\n{kontext}\n\nFrage: {frage}"}],
    )
    # nur die Text-Blöcke nehmen, den Denk-Block überspringen
    return "".join(block.text for block in antwort.content if block.type == "text") 


# Frage-Antwort-Schleife im Terminal
print("EU AI Act & DSGVO Wissensbot. Tippe 'exit' zum Beenden.\n")
while True:
    frage = input("Deine Frage: ")
    if frage.lower() in ["exit", "quit", "q"]:
        break
    print("\n" + antworten(frage) + "\n")