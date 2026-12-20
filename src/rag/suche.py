# Stellt eine Frage an die Vektordatenbank und zeigt die 3 passendsten Gesetzesstellen.
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

MODELL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"  # MUSS dasselbe Modell wie beim Indexieren sein

client = chromadb.PersistentClient(path="data/chroma")
embedding = SentenceTransformerEmbeddingFunction(model_name=MODELL)
sammlung = client.get_collection(name="gesetze", embedding_function=embedding)

frage = "Darf ich Gesichtserkennung im Supermarkt einsetzen?"

ergebnis = sammlung.query(query_texts=[frage], n_results=3)   # die 3 nächsten Nachbarn suchen

print(f"Frage: {frage}\n")
for text, etikett in zip(ergebnis["documents"][0], ergebnis["metadatas"][0]):
    print(f"📄 {etikett['gesetz']} | {etikett['abschnitt']} – {etikett['titel']}")
    print(f"   {text[:200]}...\n")