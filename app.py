# Die Webseite für den Wissensbot: gleiche Logik wie bot.py, nur mit Chat-Fenster statt Terminal.
import chromadb
import streamlit as st
from anthropic import Anthropic
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
from dotenv import load_dotenv

load_dotenv()

MODELL_EMBEDDING = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
MODELL_CLAUDE = "claude-haiku-5-5"
ANZAHL_TREFFER = 5

ANWEISUNG = """Du bist ein Assistent für den EU AI Act und die DSGVO.
Beantworte die Frage NUR mit den Gesetzesstellen, die dir unten mitgegeben werden.
Nenne zu jeder Aussage die Quelle in eckigen Klammern, z. B. [AI Act, Artikel 5].
Wenn die Gesetzesstellen die Frage nicht beantworten, sag ehrlich:
"Dazu finde ich in den vorliegenden Gesetzestexten keine Grundlage."
Antworte in der Sprache der Frage, klar und verständlich. Dies ist keine Rechtsberatung."""


@st.cache_resource
def laden():
    """Lädt Datenbank und Claude nur EINMAL, nicht bei jeder Frage neu."""
    sammlung = chromadb.PersistentClient(path="data/chroma").get_collection(
        name="gesetze",
        embedding_function=SentenceTransformerEmbeddingFunction(model_name=MODELL_EMBEDDING),
    )
    return sammlung, Anthropic()


sammlung, claude = laden()


def suchen(frage):
    ergebnis = sammlung.query(query_texts=[frage], n_results=ANZAHL_TREFFER)
    stellen = []
    for text, etikett in zip(ergebnis["documents"][0], ergebnis["metadatas"][0]):
        quelle = f"{etikett['gesetz']}, {etikett['abschnitt']} ({etikett['titel']})"
        stellen.append(f"--- Quelle: {quelle} ---\n{text}")
    return "\n\n".join(stellen)


def antworten(frage):
    kontext = suchen(frage)
    antwort = claude.messages.create(
        model=MODELL_CLAUDE,
        max_tokens=16000,
        system=ANWEISUNG,
        messages=[{"role": "user", "content": f"Gesetzesstellen:\n{kontext}\n\nFrage: {frage}"}],
    )
    return "".join(block.text for block in antwort.content if block.type == "text")


# Ab hier: das, was man auf der Webseite sieht
st.title("⚖️ EU AI Act & DSGVO Wissensbot")
st.caption("Antwortet nur aus den Gesetzestexten, mit Quellenangabe. Keine Rechtsberatung.")

frage = st.chat_input("Stell deine Frage zum AI Act oder zur DSGVO")
if frage:
    st.chat_message("user").write(frage)
    with st.chat_message("assistant"):
        with st.spinner("Ich suche in den Gesetzestexten ..."):
            st.write(antworten(frage))