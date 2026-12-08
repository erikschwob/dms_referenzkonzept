# 01 Referenzarchitektur

Dieses Dokument beschreibt das Zielbild der DMS-Architektur für die Universität
Musterstadt: welche Bausteine es gibt, warum, und wie ein Dokument sie
durchläuft. Als Engine-Referenz dient **Paperless-ngx**, das ich privat produktiv
betreibe. Der Fokus liegt auf dem Zusammenspiel der Komponenten, nicht auf einer
konkreten Deployment-Ausprägung.

## Überblick (Komponentendiagramm)

```mermaid
flowchart LR
    subgraph Erfassung
        MAIL[E-Mail-Postfach]
        SCAN[Scanner / Import]
        UPLOAD[Weboberflaeche]
    end
    subgraph Verarbeitung
        OCR[OCR / Texterkennung]
        CLASS[Klassifikation & Metadaten]
    end
    subgraph Kern
        INDEX[(Volltext-Index)]
        STORE[(Dokumentspeicher)]
        DB[(Metadaten-DB)]
    end
    subgraph Steuerung
        WF[Workflow-Engine]
        RBAC[Rechte / RBAC]
        RET[Aufbewahrung / Retention]
    end
    subgraph Integrationen
        HR[HR / Identity-API]
        ERP[ERP / Finanzen]
        ARCH[Langzeitarchiv]
    end
    USER[Nutzer:innen]

    MAIL --> OCR
    SCAN --> OCR
    UPLOAD --> OCR
    OCR --> CLASS
    CLASS --> DB
    CLASS --> STORE
    CLASS --> INDEX
    DB --> WF
    WF --> RET
    RBAC -.schützt.-> STORE
    RBAC -.schützt.-> DB
    HR --> RBAC
    ERP --> CLASS
    RET --> ARCH
    USER --> UPLOAD
    USER --> INDEX
```

*Abbildung: Referenzarchitektur. Ein Dokument fließt von der Erfassung über
Texterkennung und Klassifikation in den Kern (Speicher, Metadaten, Index) und
wird dort von Workflow, Rechten und Aufbewahrung gesteuert. Integrationen speisen
Stammdaten ein und übernehmen Dokumente ins Langzeitarchiv.*

## Bausteine und Begründung

| Baustein | Aufgabe | Warum so |
|---|---|---|
| **Erfassung** | E-Mail-Ingest, Scan-Import, Upload | Dokumente kommen auf mehreren Wegen; ein einheitlicher Eingang verhindert Insellösungen. Paperless-ngx holt Mail-Anhänge automatisch. |
| **OCR** | durchsuchbaren Text erzeugen | Ohne Volltext keine ernsthafte Suche. OCR macht auch gescannte Papierpost auffindbar. |
| **Klassifikation & Metadaten** | Dokumenttyp, Korrespondent, Tags, Kostenstelle zuweisen | Metadaten sind die Grundlage für Auffindbarkeit, Aufbewahrung und Workflow. Siehe [02 Governance](02_governance.md). |
| **Dokumentspeicher** | die eigentlichen Dateien vorhalten | Trennung von Datei und Metadaten erlaubt getrennte Sicherung und Skalierung. |
| **Metadaten-DB** | strukturierte Attribute, Beziehungen | ermöglicht Filter, Kennzahlen (siehe [dms_report.py](../scripts/dms_report.py)) und Rechteprüfung. |
| **Volltext-Index** | schnelle Suche über Inhalte | Nutzer suchen nach Inhalt, nicht nach Dateipfaden. |
| **Workflow-Engine** | Aufgaben steuern (Prüfung, Freigabe) | bildet die Geschäftsprozesse ab, siehe [04 Prozesse](04_prozesse/). |
| **RBAC / Rechte** | Zugriff nach Rolle und Einrichtung | Least Privilege, Trennung nach Einrichtung. Siehe [03 Berechtigungskonzept](03_berechtigungskonzept.md). |
| **Aufbewahrung / Retention** | Fristen überwachen, Archivierung/Löschung anstoßen | rechtliche Pflicht und Datenschutz. Siehe [retention_job.py](../scripts/retention_job.py). |
| **Integrationen** | HR/Identity, ERP, Langzeitarchiv | Stammdaten nicht doppelt pflegen; archivwürdige Unterlagen geordnet übergeben. Siehe [05 Integrationen](05_integrationen.md). |

## Lebensweg eines Dokuments (Beispiel Rechnung)

```mermaid
sequenceDiagram
    participant M as E-Mail-Postfach
    participant P as DMS (Paperless-ngx)
    participant S as Sachbearbeitung
    participant F as Einrichtungsadmin
    participant A as Archiv

    M->>P: Rechnung als PDF-Anhang
    P->>P: OCR + Klassifikation (Typ=rechnung)
    P->>S: Aufgabe "erfassen/prüfen"
    S->>P: Metadaten ergänzen (Kostenstelle, Betrag)
    P->>F: Aufgabe "sachliche Freigabe"
    F->>P: Freigabe erteilt
    P->>P: Status=abgelegt, Aufbewahrung 10 Jahre
    Note over P,A: Nach Ablauf der Frist: Retention-Prüfung
    P->>A: Übergabe/Löschung nach Bestätigung
```

*Abbildung: Der Weg einer Rechnung vom Posteingang bis zur fristgerechten
Aufbewahrung. Der zugehörige Prozess ist in
[04_prozesse/rechnungseingang.md](04_prozesse/rechnungseingang.md) beschrieben.*

## Warum Paperless-ngx als Referenz

- **Erprobt und quelloffen:** MIT-nahe Lizenz, aktive Community, keine
  Lizenzkosten.
- **Deckt den Kern ab:** OCR, Volltext, Korrespondenten/Dokumenttypen/Tags,
  E-Mail-Ingest, REST-API, Workflows.
- **Aus der Praxis bekannt:** Ich betreibe es privat und kenne Betrieb, Backup und
  Grenzen aus eigener Erfahrung.

**Grenzen der Referenz:** Paperless-ngx ist kein spezialisiertes
Verwaltungs-Fachverfahren und keine E-Akte nach OZG/EGovG im vollen Umfang. Für
hochschulweiten Produktivbetrieb wären Fragen wie Mandantenfähigkeit,
Hochverfügbarkeit und Schnittstellen zu Fachverfahren gesondert zu bewerten. Das
ist bewusst außerhalb dieses Konzeptrahmens und wäre Teil einer echten
Anforderungsanalyse.
