# Universitäts-DMS: Referenzkonzept

Ein Referenzkonzept für das Dokumentenmanagement einer fiktiven Universität. Es
beschreibt, wie Dokumente erfasst, abgelegt, geschützt und fristgerecht gelöscht
werden, wie die Abläufe dazu aussehen und wie man die Menschen mitnimmt, die
täglich damit arbeiten.

> Eigenes Projekt von Erik Schwob. Universität, Daten und Personen sind erfunden,
> Annahmen sind als solche gekennzeichnet.

*(English version below / englische Fassung weiter unten.)*

---

## Worum es geht

Die fiktive **Universität Musterstadt** will ihr Dokumentenmanagement neu
aufstellen. Das Konzept beantwortet dafür vier Fragen: Wie soll das System
aussehen? Wie werden Rechte und Fristen geregelt? Welche Abläufe lassen sich
automatisieren? Wie werden die Nutzerinnen und Nutzer geschult?

Als Beispielsystem dient **Paperless-ngx**, ein quelloffenes DMS, das ich privat
betreibe (Texterkennung, Volltextsuche, automatischer E-Mail-Einzug, mehrstufige
Datensicherung). Der Schwerpunkt liegt auf Konzept, Regeln, Prozessen und
Dokumentation.

## Was enthalten ist und was nicht

- **Enthalten:** ein Konzept mit benannten Annahmen, Dokumentation, Diagramme und
  kleine lauffähige Python-Skripte auf Beispieldaten.
- **Nicht enthalten:** ein Produktivsystem oder der Nachbau eines realen
  Uni-Systems. SOAP und die Datenbank sind nur konzeptionell beschrieben.

## Navigationskarte

| Bereich | Inhalt |
|---|---|
| [praesentation/](praesentation/) | **Projektpräsentation** (LaTeX Beamer, PDF): erklärt das Gesamtprojekt in 14 Folien |
| [docs/00_annahmen.md](docs/00_annahmen.md) | Fundament: fiktive Uni, Zahlen, Einrichtungen, Dokumenttypen, Fristen |
| [docs/01_architektur.md](docs/01_architektur.md) | Referenzarchitektur mit Diagrammen, Weg eines Dokuments |
| [docs/02_governance.md](docs/02_governance.md) | Namenskonvention, Metadatenschema, Lebenszyklus |
| [docs/03_berechtigungskonzept.md](docs/03_berechtigungskonzept.md) | RBAC, Rollen-Rechte-Matrix, Least Privilege |
| [docs/04_prozesse/](docs/04_prozesse/) | Prozessmodelle (Rechnung, Immatrikulation, Berufung) und Landkarte |
| [docs/05_integrationen.md](docs/05_integrationen.md) | E-Mail-Ingest, REST-Mock, SOAP nur konzeptionell |
| [docs/06_datensicherung.md](docs/06_datensicherung.md) | 3-2-1-Sicherung, Restore-Test, Monitoring |
| [docs/07_datenschutz_grundschutz.md](docs/07_datenschutz_grundschutz.md) | DSGVO-Löschkonzept, Schutzbedarf (BSI) |
| [docs/08_nutzungsszenarien.md](docs/08_nutzungsszenarien.md) | drei konkrete Nutzungsszenarien (User Stories) |
| [docs/adr/](docs/adr/) | Entscheidungsdokumentation (ADRs) |
| [docs/glossar.md](docs/glossar.md) | Begriffe einheitlich erklärt |
| [scripts/](scripts/) | sechs illustrative Python-Skripte auf Beispieldaten |
| [governance/](governance/) | Metadatenschema, Rollen, Workflows (YAML) |
| [schulung/](schulung/) | Onboarding DE/EN, Spickzettel, Fragebögen, Schulungs-Outline |
| [beispiele/](beispiele/) | fiktive Beispieldaten |

## Skripte ausprobieren

```
python -m venv .venv
.venv/Scripts/activate            # Windows (Linux/macOS: source .venv/bin/activate)
pip install -r scripts/requirements.txt

python scripts/namens_check.py
python scripts/dms_report.py
python scripts/retention_job.py --nur-faellig
```

Details in [scripts/README.md](scripts/README.md). Drei der Skripte laufen ganz
ohne Fremdpakete.

## Nächste Schritte

1. **Anforderungen mit echten Beteiligten klären:** die Fragebögen aus
   [schulung/](schulung/) in den Einrichtungen einsetzen und die
   [Annahmen](docs/00_annahmen.md) daran prüfen.
2. **Weitere Prozesse modellieren** (Beschaffung, Gremien, Personaleinstellung).
3. **Integrationen konkretisieren:** die HR-Anbindung gegen ein echtes Testsystem
   prüfen, mögliche SOAP-Altsysteme klären.
4. **Datenschutz vertiefen:** das Löschkonzept mit den Datenschutzbeauftragten
   verbindlich machen, Protokollierung ausarbeiten.
5. **Pilot mit einer Einrichtung:** klein starten, Zufriedenheit messen, danach
   ausweiten.

---

# University DMS: Reference Concept (English)

A reference concept for document management at a fictional university. It
describes how documents are captured, stored, protected and deleted on time, what
the related processes look like, and how to support the people who work with them
every day.

> A personal project by Erik Schwob. University, data and people are fictional,
> assumptions are marked as such.

## The idea

The fictional **Musterstadt University** wants to reorganise its document
management. The concept answers four questions: What should the system look like?
How are permissions and retention periods handled? Which processes can be
automated? How are users trained?

The example system is **Paperless-ngx**, an open-source DMS that I run privately
(OCR, full-text search, automatic e-mail intake, multi-tier backup). The focus is
on concept, rules, processes and documentation.

## What is included and what is not

- **Included:** a concept with stated assumptions, documentation, diagrams and
  small runnable Python scripts on sample data.
- **Not included:** a production system or a copy of a real university system.
  SOAP and the database are described conceptually only.

## Navigation

The documentation is mostly in German. Key entry points:
[assumptions](docs/00_annahmen.md), [architecture](docs/01_architektur.md),
[governance](docs/02_governance.md),
[access control](docs/03_berechtigungskonzept.md),
[processes](docs/04_prozesse/), [integrations](docs/05_integrationen.md),
[backup](docs/06_datensicherung.md),
[data protection](docs/07_datenschutz_grundschutz.md), [scripts](scripts/),
[training](schulung/), [usage scenarios](docs/08_nutzungsszenarien.md) and a
[LaTeX Beamer project presentation](praesentation/) (in German, PDF included).
An English onboarding sheet is in
[schulung/onboarding_infozettel_EN.md](schulung/onboarding_infozettel_EN.md).

---

## Lizenz

[MIT](LICENSE). Fiktive Daten und Namen. Kein Bezug zu realen Personen oder
Einrichtungen.
