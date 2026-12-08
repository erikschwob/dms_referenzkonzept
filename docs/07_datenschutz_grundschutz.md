# 07 Datenschutz und BSI-Grundschutz

Dieses Dokument ordnet, was DSGVO und BSI-Grundschutz für das DMS bedeuten. Es ist ein
Konzept auf Referenzniveau, keine fertige Grundschutz-Zertifizierung; die
verbindliche Umsetzung erfolgt mit Datenschutzbeauftragten und
Informationssicherheitsbeauftragten der Einrichtung.

> **Hinweis:** Struktur, Schutzbedarf und Löschkonzept sind ein Vorschlag und ersetzen
> keine rechtliche Prüfung.

## DSGVO: die relevanten Grundsätze im DMS

| Grundsatz (Art. 5 DSGVO) | Umsetzung im Referenzkonzept |
|---|---|
| Rechtmäßigkeit, Zweckbindung | Dokumenttypen tragen einen klaren Zweck; Zugriff nach Rolle |
| Datenminimierung | nur erforderliche Metadaten; keine Sammlung auf Vorrat |
| Richtigkeit | Metadaten aus führenden Systemen (HR), Korrekturwege |
| Speicherbegrenzung | Aufbewahrungsfristen + Retention-Prozess, siehe unten |
| Integrität und Vertraulichkeit | RBAC, Vertraulichkeitsstufen, Verschlüsselung, Backup |
| Rechenschaftspflicht | Protokollierung, versionierte Governance, ADRs |

## Löschkonzept (Speicherbegrenzung konkret)

Der stärkste DSGVO-Hebel im DMS ist die kontrollierte Löschung nach Fristablauf.

```mermaid
flowchart TD
    START[Frist erreicht oder archivwürdig] --> LISTE[retention_job.py erzeugt Vorschlagsliste]
    LISTE --> PRUEF[Justiziariat prüft rechtlich]
    PRUEF --> ENTSCH{Ausgang?}
    ENTSCH -- noch benötigt --> HALT[Frist verlängern und Grund dokumentieren]
    ENTSCH -- archivwürdig 99 --> ARCH[an Universitätsarchiv übergeben]
    ENTSCH -- löschbar --> LOESCH[Löschung inkl. Sicherungen berücksichtigen]
    ARCH --> PROTO[Vorgang protokollieren]
    LOESCH --> PROTO
```

*Abbildung: Kein automatischer Vollzug. Nach fachlicher Prüfung im
Vier-Augen-Prinzip gibt es drei Ausgänge (verlängern, an das Universitätsarchiv
übergeben, löschen); jeder wird protokolliert. Auch Sicherungen werden bei
Löschentscheidungen mitgedacht.*

**Wichtig:** Löschfristen und Löschpflichten können kollidieren mit
Aufbewahrungspflichten (z. B. steuerlich). Der Konflikt wird bewusst dem
Justiziariat vorgelegt, nicht vom Skript entschieden.

## Betroffenenrechte

Das DMS muss Auskunfts-, Berichtigungs- und Löschersuchen unterstützen. Durch die
strukturierte Suche nach Korrespondent und Metadaten lassen sich Dokumente einer
Person auffindbar machen, was Auskunft und Löschung praktisch umsetzbar macht.

## BSI-Grundschutz: Schutzbedarfsfeststellung (light)

Der Schutzbedarf wird je Grundwert eingeschätzt. Beispielhafte Einordnung für die
wichtigsten Dokumentklassen:

| Dokumentklasse | Vertraulichkeit | Integrität | Verfügbarkeit |
|---|---|---|---|
| Sitzungsprotokoll | normal | hoch | normal |
| Rechnung / Vertrag | normal bis hoch | hoch | normal |
| Prüfungsakte | hoch | hoch | normal |
| Personaldokument | hoch | hoch | normal |
| Berufungsakte | hoch | hoch | normal |

*Begründung: Prüfungs-, Personal- und Berufungsunterlagen enthalten sensible
personenbezogene Daten (hohe Vertraulichkeit). Integrität ist durchweg hoch, weil
Dokumente Beweis- und Nachweischarakter haben.*

## Abgeleitete Maßnahmen (Auszug)

| Schutzziel | Maßnahme im Konzept |
|---|---|
| Vertraulichkeit | RBAC, Least Privilege, Vertraulichkeitsstufen, Verschlüsselung ruhender Daten |
| Integrität | Versionierung, Protokollierung, Prüfsummen in Backups |
| Verfügbarkeit | 3-2-1-Sicherung, Restore-Tests, Monitoring |
| Nachvollziehbarkeit | Zugriffs- und Änderungsprotokolle, revisionssichere Ablage |
| Datensparsamkeit | definierte Metadaten, keine Sammlung auf Vorrat |

## Beschäftigtendaten und Personalrat

Personalakten und andere Beschäftigtendaten (Dokumenttyp `personaldokument`,
Schutzbedarf sehr_hoch) sind besonders geschützt. Ihre Verarbeitung im DMS
(Zugriffskreise, Protokollierung, mögliche Auswertungen) unterliegt der
**Mitbestimmung des Personalrats** nach Personalvertretungsrecht. Solche Regeln
setzt nicht die IT einseitig, sondern sie werden mit Personalrat und
Datenschutzbeauftragten abgestimmt und dokumentiert (z. B. als Dienstvereinbarung).
Konsequenz im DMS: engster Zugriffskreis (Abteilung 3 Personal), lückenlose
Zugriffsprotokollierung, keine unbeteiligte Einsicht.

## Grenzen

- Keine vollständige Grundschutz-Modellierung nach IT-Grundschutz-Kompendium.
- Keine Rechtsberatung; rechtliche Fristen sind Annahmen (siehe
  [00 Annahmen](00_annahmen.md)).
- Verbindliche Umsetzung nur gemeinsam mit den zuständigen Beauftragten.
