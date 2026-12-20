⚖️ EU AI Act & DSGVO Wissensbot
Live-Demo: https://eu-ai-act-dsgvo-bot.streamlit.app/

Ein KI-Assistent, der Fragen zum EU AI Act und zur DSGVO beantwortet: nur aus den Gesetzestexten, mit Quellenangabe zu jeder Aussage. Findet er keine Grundlage, sagt er das ehrlich, statt etwas zu erfinden.

Dies ist ein Lern- und Portfolio-Projekt und keine Rechtsberatung.

Das Problem
Unternehmen setzen KI immer stärker ein, besonders in Marketing und Leadgenerierung: KI-Agenten schreiben Texte, erzeugen Bilder, sprechen Interessenten im Chat an und werten Kontaktdaten aus. Dabei tauchen ständig dieselben Fragen auf:

Muss ich KI-generierte Bilder oder Texte kennzeichnen? (AI Act, Art. 50)
Darf ich Leads mit KI auswerten und anschreiben? (DSGVO, z. B. Art. 6 und Art. 21)
Muss ein Chatbot sagen, dass er eine KI ist? (AI Act, Art. 50)
Seit Februar 2025 müssen Unternehmen außerdem dafür sorgen, dass alle Beschäftigten, die mit KI arbeiten, ausreichende KI-Kompetenz haben (AI Act, Art. 4). Die Antworten stehen in zwei Gesetzen mit zusammen über 200 Artikeln. Für Mitarbeitende in Fachabteilungen ist das schwer zugänglich, und die Rechtsabteilung kann nicht jede Alltagsfrage sofort beantworten.

Die Lösung
Der Wissensbot gibt eine schnelle, nachvollziehbare erste Orientierung:

Antworten in einfacher Sprache, direkt aus dem Gesetzestext
Jede Aussage mit Quelle, z. B. [AI Act, Artikel 50], damit man sie selbst prüfen kann
Ehrliche Ablehnung, wenn die Gesetze die Frage nicht abdecken (z. B. Urheberrecht oder Haftung im Straßenverkehr)
Beispielfragen zum Ausprobieren:

„Müssen KI-generierte Bilder für Social Media gekennzeichnet werden?“
„Darf ich Gesichtserkennung im Supermarkt einsetzen?“
„Wie hoch können Bußgelder nach der DSGVO sein?“
So funktioniert es
Das Prinzip heißt RAG (Retrieval-Augmented Generation): erst passende Stellen suchen, dann eine Antwort daraus formulieren. Ähnlich wie ein Mitarbeiter, der erst im Gesetzbuch nachschlägt und dann antwortet.

Frage  →  1. Suche: die 5 passendsten Gesetzesstellen finden
       →  2. Antwort: Claude formuliert daraus eine Antwort mit Quellen
Schritt	Was passiert	Werkzeug
Daten	Offizielle Texte von AI Act und DSGVO (Amtsblatt der EU, PDF)	pypdf
Aufteilen	Texte in Artikel und Anhänge zerlegt (225 Abschnitte, 1.328 Suchbausteine)	Python
Suche	Bedeutungsbasierte Suche, auch über Sprachgrenzen hinweg	sentence-transformers, Chroma
Antwort	Sprachmodell mit klaren Regeln: nur Quellen nutzen, immer zitieren	Claude (Anthropic)
Oberfläche	Web-Demo im Browser	Streamlit
Meine Entscheidungen und warum
Nur aus den Quellen antworten: Sprachmodelle neigen dazu, plausibel klingende Antworten zu erfinden („Halluzinationen“). Bei Rechtsfragen ist das riskant. Deshalb darf der Bot nur die gefundenen Gesetzesstellen nutzen und muss jede Aussage belegen.
Suchmodell läuft lokal und kostenlos: Die Gesetzestexte werden ohne externen Dienst für die Suche aufbereitet. Das Modell ist mehrsprachig, Kolleginnen und Kollegen können also auch auf Englisch fragen.
Prototyp statt Produkt: Streamlit ermöglicht schnell eine testbare Demo. Für den Betrieb im Unternehmen würde ich Oberfläche und Logik trennen und eine Datenbank wie PostgreSQL nutzen.
Grenzen (bewusst benannt)
Der Bot kennt nur AI Act und DSGVO, keine nationalen Gesetze, Leitlinien oder Urteile.
Die eingegebene Frage und die gefundenen Gesetzesstellen werden zur Beantwortung an die Claude-API übermittelt. Deshalb: keine personenbezogenen Daten in Fragen eingeben.
Allgemeine Begriffsbestimmungen (Art. 3) tauchen manchmal häufiger in den Suchergebnissen auf als nötig.
Keine Rechtsberatung: Die Antworten sind eine erste Orientierung, keine verbindliche Auskunft.
Nächste Schritte
Antwortqualität mit einem festen Fragenkatalog messen
Weitere Quellen ergänzen (z. B. Leitlinien des Europäischen Datenschutzausschusses)
Suche verbessern, damit die wirklich passenden Artikel weiter oben landen
Lokal starten (für Interessierte)
git clone https://github.com/brkstm/eu-ai-act-rag.git
cd eu-ai-act-rag
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
echo 'ANTHROPIC_API_KEY=dein-schluessel' > .env
streamlit run app.py
Projektstruktur
app.py                 Web-Oberfläche (Streamlit)
src/rag/chunken.py     Gesetzestexte in Artikel aufteilen
src/rag/indexieren.py  Suchdatenbank aufbauen
src/rag/suche.py       Suche testen
src/rag/bot.py         Bot im Terminal
data/raw/              Original-PDFs (AI Act, DSGVO)
data/chroma/           Suchdatenbank

# eu-ai-act-rag
EU AI Act &amp; DSGVO RAG-Assistent
