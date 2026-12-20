#Chunken ist deshalb wichtig, dass wir die Daten in kleinere Teile zerlegen können, um sie effizienter zu verarbeiten und zu analysieren. Durch das Chunking können wir große Datensätze in handlichere Segmente aufteilen, was die Leistung verbessert und die Verarbeitungsgeschwindigkeit erhöht. Dadurch müssen wir die KI nicht durch den gesamten Datensatz gleichzeitig belasten, sondern können gezielt auf kleinere Abschnitte zugreifen. Dies erleichtert auch die Suche nach relevanten Informationen und ermöglicht eine bessere Organisation der Daten. Insgesamt trägt das Chunking dazu bei, die Effizienz und Effektivität der Datenanalyse zu steigern.

import json
import logging
import re
from pathlib import Path
from pypdf import PdfReader

#PDF Fehler vorerst ausblenden, im BACKEND werden sie trotzdem behandelt
logging.getLogger("pypdf").setLevel(logging.ERROR)

#Offizielle Gesetztesdokumente mit Namen und Versionierung
Gesetze = {
    "ai_act": "EU AI Act (VO 2024/1689)",
    "dsgvo": "DSGVO (VO 2016/679)",
}

#Deklarieren eines Musters für die einzelnen Zeilen z.B. Artikel 12 oder Anhang III
MUSTER = re.compile(r"(?:^|(?<=[A-ZÄÖÜ]))(Artikel \d+|ANHANG [IVXLC]+)[ \t]*$", re.MULTILINE)

def pdf_zu_text(pfad):
    """Liest alle Seiten einer PDF und gibt den Text als einen langen String zurück"""
    reader = PdfReader(pfad)
    return"".join([seite.extract_text() for seite in reader.pages])

def in_chunks_zerlegen(text, gesetz):
    """Schneidet den Text an jeder Artikel-/Anhang-Überschrift auf."""
    treffer = list(MUSTER.finditer(text))
    chunks = []
    for i, t in enumerate(treffer):
        start = t.start()
        end = treffer[i + 1].start() if i + 1 < len(treffer) else len(text)
        chunk_text = text[start:end].strip()
        zeilen = chunk_text.split("\n")                         # <-- NEU: Text in Zeilen aufteilen
        chunks.append({
            "gesetz": gesetz,
            "abschnitt": t.group(1),                            # z. B. "Artikel 5"
            "titel": zeilen[1] if len(zeilen) > 1 else "",
            "text": chunk_text,                                 # <-- NEU: chunk_text statt inhalt
        })
    return chunks                                               # <-- NEU: 4 Leerzeichen, auf Höhe von "for"

alle_chunks = []
for datei, gesetz in Gesetze.items():
    text = pdf_zu_text(f"data/raw/{datei}.pdf")
    chunks = in_chunks_zerlegen(text, gesetz)
    print(f"{gesetz}: {len(chunks)} Chunks.")
    alle_chunks += chunks

#Zwischenspeichern der Suchergebnisse
ziel = Path("data/processed")
ziel.mkdir(parents=True, exist_ok=True)
with open(ziel / "chunks.json", "w", encoding="utf-8") as f:
    json.dump(alle_chunks, f, ensure_ascii=False, indent=2)

    print(f"Gespeicherte: {len(alle_chunks)} Chunks in data/processed/chunks.json")