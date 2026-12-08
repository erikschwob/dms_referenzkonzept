# Prozesslandkarte

Diese Übersicht ordnet die dokumentenbezogenen Prozesse in das Gesamtbild ein:
welche Prozesse es gibt, welche Dokumenttypen sie erzeugen und welche Rollen und
Fristen daran hängen. Sie ist die Landkarte, die die einzelnen Prozessmodelle
verbindet.

## Landkarte

```mermaid
flowchart LR
    subgraph Kernprozesse
        P1[Rechnungseingang]
        P2[Immatrikulationsunterlagen]
        P3[Berufungsverfahren]
    end
    subgraph Unterstuetzung
        G[Governance & Metadaten]
        R[RBAC / Rechte]
        RET[Aufbewahrung / Retention]
        BK[Datensicherung]
    end
    P1 --> G
    P2 --> G
    P3 --> G
    G --> R
    G --> RET
    RET --> BK
```

*Abbildung: Die Kernprozesse nutzen dieselbe Governance, dieselben Rechte und
dieselbe Aufbewahrungssteuerung. Das ist der Vorteil eines gemeinsamen DMS
gegenüber Insellösungen je Prozess.*

## Prozess-Steckbriefe

| Prozess | Dokumenttyp(en) | Hauptrolle | Aufbewahrung | Schutzbedarf |
|---|---|---|---|---|
| [Rechnungseingang](rechnungseingang.md) | rechnung | sachbearbeitung | 10 Jahre | intern |
| [Immatrikulationsunterlagen](immatrikulationsunterlagen.md) | immatrikulationsunterlage | studierendensekretariat | 5 Jahre (Annahme) | vertraulich |
| [Berufungsverfahren](berufungsverfahren.md) | berufungsakte | einrichtungsadministration, justiziariat | 30 Jahre (Annahme) | vertraulich |

## Reifegrad und nächste Prozesse

Ausgearbeitet sind die drei oben genannten Prozesse. Naheliegende weitere
Kandidaten, jeweils nach demselben Muster (Ist, Soll, Rollen, Automatisierung,
Kennzahlen):

- Beschaffung/Bestellung (Anschluss an Rechnungseingang),
- Gremiensitzungen (Einladung, Protokoll, dauerhafte Archivierung),
- Personaleinstellung (Zusammenspiel mit dem HR-System).

Diese sind bewusst als Ausbaustufe markiert, um den Konzept-Fokus des MVP nicht
zu verwässern.
