import logging 
from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)

for name in ["ai_act", "dsgvo"]:
    reader = PdfReader(f"data/raw/{name}.pdf") #PDF öffnen
    text = ""
    for seite in reader.pages: #jede Seite einzeln durchgehen
        text += seite.extract_text() #Text extrahieren

    print(f"=== {name} === ")
    print(f"Seiten: {len(reader.pages)}")
    print(f"Zeichen: {len(text)}")
#nur die ersten 300 Zeichen zeigen
    print(f"Vorschau: {text[:300]}...")
print()