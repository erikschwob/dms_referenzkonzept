# Prozess: Rechnungseingang

Dies ist der vollständig ausgearbeitete Referenzprozess. Er zeigt das Muster,
nach dem auch die anderen Prozesse beschrieben sind: Ist-Problem, Soll-Prozess,
Rollen, Automatisierungspotenzial, Kennzahlen.

## Ist-Situation und Problem

Rechnungen kommen per Post und E-Mail, teils als PDF, teils auf Papier. Ohne DMS
passiert typischerweise:

- Belege liegen in persönlichen Postfächern, sind schwer auffindbar.
- Prüf- und Freigabewege laufen per E-Mail, ohne nachvollziehbaren Stand.
- Fristen (Skonto, Zahlungsziel) geraten unter Druck.
- Bei Rückfragen der Revision fehlt die lückenlose Nachverfolgung.

**Kernproblem:** kein einheitlicher, nachvollziehbarer Weg von der eingehenden
Rechnung bis zur revisionssicheren Ablage.

## Soll-Prozess

```mermaid
flowchart TD
    START([Rechnung geht ein]) --> INGEST[DMS erfasst automatisch<br/>E-Mail-Anhang oder Scan]
    INGEST --> OCR[OCR + Klassifikation<br/>Typ = rechnung]
    OCR --> META[Sachbearbeitung ergänzt<br/>Korrespondent, Kostenstelle, Betrag]
    META --> CHECK{Sachlich korrekt?}
    CHECK -- nein --> RUECK[Rücklauf mit Begründung]
    RUECK --> META
    CHECK -- ja --> FREI[Einrichtungsadmin gibt frei]
    FREI --> PAY[Zahlungsfreigabe an Finanzen]
    PAY --> ABLAGE[Status = abgelegt<br/>Aufbewahrung 10 Jahre]
    ABLAGE --> ENDE([Revisionssicher abgelegt])
```

*Abbildung: Soll-Prozess Rechnungseingang. Jeder Schritt ist im DMS als Aufgabe
sichtbar, mit Zuständigkeit und Bearbeitungsstand. Die maschinenlesbare
Ablaufdefinition steht in
[governance/workflows.yaml](../../governance/workflows.yaml).*

## Rollen und Zuständigkeiten

| Schritt | Rolle | Aufgabe | SLA (Annahme) |
|---|---|---|---|
| Erfassung | sachbearbeitung | Metadaten ergänzen | 8 h |
| Sachliche Prüfung | einrichtungsadministration | Leistung/Bestellbezug bestätigen | 24 h |
| Freigabe | einrichtungsadministration | Zahlungsfreigabe oder Rücklauf | 24 h |
| Ablage | dms_administrator | Status, Aufbewahrung, Index | 4 h |

## Automatisierungspotenzial

- **Automatischer Ingest:** Mail-Anhänge landen ohne manuelles Speichern im DMS
  (Paperless-ngx-Mail-Regel).
- **Vorklassifikation:** Dokumenttyp und Korrespondent werden vorgeschlagen.
- **Namensprüfung** beim Import über [namens_check.py](../../scripts/namens_check.py).
- **Fristenüberwachung** über [retention_job.py](../../scripts/retention_job.py).
- **Eskalation** bei SLA-Überschreitung (siehe workflows.yaml).

## Kennzahlen (was gemessen wird)

- Durchlaufzeit vom Eingang bis zur Freigabe.
- Anteil automatisch korrekt vorklassifizierter Rechnungen.
- Zahl der Rückläufe (Qualität der Ersterfassung).
- Skonto-Quote (rechtzeitige Zahlung).

Die Bestandsauswertung liefert [dms_report.py](../../scripts/dms_report.py).

## Nutzen

Ein nachvollziehbarer, schneller und prüfsicherer Weg. Die Sachbearbeitung
findet Belege sofort, die Freigabe ist dokumentiert, die Revision kann jederzeit
den Stand einsehen, und Fristen werden eingehalten.
