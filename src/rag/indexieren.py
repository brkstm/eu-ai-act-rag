# Rechnet alle Chunks in Embeddings um und speichert sie in der Vektordatenbank Chroma.
import json
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

MODELL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"  # versteht Deutsch, lokal & kostenlos
MAX_ZEICHEN = 600     # so viel Text liest das Modell gut auf einmal
UEBERLAPPUNG = 100    # Stücke überlappen, damit kein Satz verloren geht


def in_stuecke_teilen(text):
    """Teilt einen langen Artikel in kleinere, leicht überlappende Stücke."""
    stuecke = []
    start = 0
    while start < len(text):
        stuecke.append(text[start:start + MAX_ZEICHEN])
        start += MAX_ZEICHEN - UEBERLAPPUNG
    return stuecke


# 1. Chunks aus Schritt 3 laden
with open("data/processed/chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

# 2. Datenbank öffnen (wird im Ordner data/chroma gespeichert)
client = chromadb.PersistentClient(path="data/chroma")
embedding = SentenceTransformerEmbeddingFunction(model_name=MODELL)
sammlung = client.get_or_create_collection(name="gesetze", embedding_function=embedding)

# 3. Jeden Artikel in Stücke teilen und mit Etikett vorbereiten
ids, texte, etiketten = [], [], []
for chunk in chunks:
    for nr, stueck in enumerate(in_stuecke_teilen(chunk["text"])):
        ids.append(f"{chunk['gesetz']} | {chunk['abschnitt']} | {nr}")
        texte.append(stueck)
        etiketten.append({
            "gesetz": chunk["gesetz"],
            "abschnitt": chunk["abschnitt"],
            "titel": chunk["titel"],
        })

# 4. Alles in die Datenbank schreiben (Embeddings werden dabei automatisch berechnet)
print(f"Berechne Embeddings für {len(texte)} Stücke ... (dauert 1-3 Minuten)")
sammlung.upsert(ids=ids, documents=texte, metadatas=etiketten)
print(f"Fertig! Die Datenbank enthält jetzt {sammlung.count()} Einträge.")