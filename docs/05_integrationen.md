# 05 Integrationen

Ein DMS entfaltet seinen Wert erst im Verbund. Dieses Dokument beschreibt die
Schnittstellen des Referenzkonzepts: E-Mail-Ingest, REST-Anbindung an ein
HR-/Identity-System und SOAP (nur konzeptionell).

> **Hinweis:** Die REST-Anbindung ist mit lauffähigem Mock-Code gezeigt, SOAP ist nur
> konzeptionell beschrieben.

## Überblick

```mermaid
flowchart LR
    HR[HR / Identity-System] -- REST/JSON --> DMS[DMS]
    MAIL[Funktionspostfach] -- IMAP-Ingest --> DMS
    ERP[ERP / Finanzen] -- REST --> DMS
    DMS -- Export/Archivpaket --> ARCH[Langzeitarchiv]
    LEGACY[Altsystem nur SOAP] -. konzeptionell .-> DMS
```

*Abbildung: Integrationslandschaft. Durchgezogene Linien sind konkret
beschrieben, die gepunktete SOAP-Linie ist bewusst nur konzeptionell.*

## E-Mail-Ingest

**Prinzip:** Ein Funktionspostfach (z. B. rechnung@uni-musterstadt.example) wird
per IMAP abgefragt. Anhänge werden automatisch importiert, klassifiziert und in
den passenden Workflow gegeben. Paperless-ngx bietet diese Mail-Regeln nativ.

**Regeln (Beispiel):**

- Absenderdomäne bekannter Lieferant, Betreff enthält „Rechnung": Typ = rechnung.
- Anhang wird als PDF übernommen, Original-Mail als Referenz behalten.
- Bei Unklarheit: Ablage in einen Prüfordner statt automatischer Zuordnung.

**Grenzen:** Spam- und Formatprüfung sind sorgfältig zu konfigurieren; das
Postfach ist ein potenzielles Einfallstor und braucht eigene Schutzmaßnahmen.

## REST-Anbindung HR/Identity (konkret, mit Mock)

**Ziel:** Nutzerkonten, Einrichtungen und Kostenstellen folgen aus dem führenden
HR-System, statt doppelt gepflegt zu werden.

Der lauffähige Mock ist
[scripts/erp_hr_sync_mock.py](../scripts/erp_hr_sync_mock.py). Er liest eine
lokale Mock-Antwort ([beispiele/hr_api_export.json](../beispiele/hr_api_export.json))
und vergleicht sie mit dem DMS-Rollenstand aus
[governance/rollen.yaml](../governance/rollen.yaml). Ausgabe sind die Aktionen,
die ein echter Sync auslösen würde: anlegen, aktualisieren, deaktivieren.

```mermaid
sequenceDiagram
    participant HR as HR-API
    participant SY as Sync-Skript
    participant DMS as DMS-Rechte
    SY->>HR: GET /mitarbeitende (im Mock: JSON-Datei)
    HR-->>SY: Nutzer, Einrichtung, Kostenstelle, Status
    SY->>DMS: Vergleich mit Iststand
    SY-->>SY: Aktionsliste (anlegen/aktualisieren/deaktivieren)
    Note over SY,DMS: Trockenlauf: keine Änderung ausgeführt
```

**Was im Echtbetrieb anders wäre:** Der Mock liest eine Datei; produktiv stünde
dort ein `requests.get(HR_API_URL)` mit Authentifizierung (Token), Fehler- und
Ratenbehandlung, und der Apply-Schritt schriebe über die DMS-API zurück.

## ERP/Finanzen

Analog zur HR-Anbindung: Kostenstellen und Freigabestatus können mit dem
Finanzsystem abgeglichen werden. Im Konzept über REST gedacht, in diesem Repo durch
das HR-Muster repräsentiert (dieselbe Technik).

## SOAP (nur konzeptionell)

Manche etablierten Verwaltungs- und Altsysteme bieten Schnittstellen nur als
SOAP-Webservice an. Konzeptionell:

- SOAP ist ein XML-basiertes Protokoll mit WSDL-Vertragsbeschreibung.
- Eine Anbindung würde einen SOAP-Client (z. B. `zeep` in Python) nutzen, der aus
  der WSDL die Operationen erzeugt.
- Vorgehen: WSDL analysieren, Authentifizierung klären, einen dünnen Adapter
  bauen, der SOAP-Antworten in dasselbe interne Format überführt wie der
  REST-Weg.

**Abgrenzung:** SOAP ist hier nicht implementiert. Eine Anbindung wäre Teil eines
echten Einführungsprojekts.

## Langzeitarchiv

Archivwürdige Unterlagen (z. B. Sitzungsprotokolle, aufbewahrung_jahre = 99)
werden nach Abschluss des Lebenszyklus als geordnetes Paket an ein
Langzeitarchiv übergeben. Der Anstoß kommt aus dem Retention-Prozess
([retention_job.py](../scripts/retention_job.py)); die konkrete Archivschnittstelle
wäre projektspezifisch zu klären.
