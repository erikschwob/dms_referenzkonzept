# 06 Datensicherung

Ein DMS ist nur so vertrauenswürdig wie seine Wiederherstellbarkeit. Dieses
Konzept überträgt eine bewährte, mehrstufige Sicherungsstrategie auf das
Uni-Setting. Es stützt sich auf eigene Praxis: Mein privates
Paperless-ngx sichere ich mehrstufig, auf ein NAS mit RAID 5 und zusätzlich an
einen zweiten Standort.

> **Hinweis:** Die konkrete Umsetzung im Universitätsrechenzentrum wäre mit dem
> dortigen Betrieb abzustimmen (vorhandene Backup-Software, Speicherorte,
> Bandroboter). Das Konzept ist übertragbar, die Werkzeuge können abweichen.

## Grundprinzip: 3-2-1

- **3** Kopien der Daten (Original + zwei Sicherungen).
- **2** verschiedene Medien/Systeme (z. B. NAS und Bandsicherung).
- **1** Kopie außer Haus (offsite), geschützt gegen lokale Schadensereignisse.

```mermaid
flowchart LR
    PROD[(Produktiv-DMS)] --> B1[NAS Standort A<br/>täglich inkrementell]
    PROD --> B2[Offsite Standort B<br/>wöchentlich voll]
    B1 --> B3[Offline-Band<br/>monatlich, ausgelagert]
```

*Abbildung: 3-2-1-Sicherung. Tägliche inkrementelle Sicherung nah, wöchentliche
Vollsicherung offsite, monatliche Offline-Kopie als Schutz gegen Ransomware und
logische Fehler.*

## Was gesichert wird

| Bestandteil | Inhalt | Hinweis |
|---|---|---|
| Dokumentspeicher | die Dateien selbst | größter Anteil, seltener geändert |
| Metadaten-DB | Attribute, Beziehungen, Rechte | klein, aber kritisch |
| Volltext-Index | Suchindex | aus Dokumenten neu aufbaubar, sekundär |
| Konfiguration | Workflows, Rollen, Mail-Regeln | versioniert im Repo abbildbar |

Wichtig: Dokumentspeicher und Metadaten-DB müssen zueinander konsistent gesichert
werden, sonst zeigen Metadaten auf fehlende Dateien.

## Restore-Test

Eine Sicherung, die nie zurückgespielt wurde, ist ein Versprechen, kein Nachweis.
Deshalb:

- regelmäßiger Test-Restore in eine isolierte Umgebung (Annahme: vierteljährlich),
- Prüfung, ob Dokumente und Metadaten zusammenpassen,
- Protokoll des letzten erfolgreichen Restores.

## Monitoring und Alarme

Der illustrative [backup_check.py](../scripts/backup_check.py) zeigt die Idee:

- Alarm, wenn die jüngste Vollsicherung älter als der Schwellwert ist,
- Alarm bei fehlgeschlagener Prüfsumme (Integritätsverletzung),
- Alarm, wenn der letzte Restore-Test zu lange her ist.

```mermaid
flowchart TD
    CHECK[backup_check.py] --> A1{Vollsicherung frisch?}
    CHECK --> A2{Prüfsummen ok?}
    CHECK --> A3{Restore-Test aktuell?}
    A1 -- nein --> ALARM[Alarm an Betrieb]
    A2 -- nein --> ALARM
    A3 -- nein --> ALARM
    A1 -- ja --> OK[ok]
    A2 -- ja --> OK
    A3 -- ja --> OK
```

*Abbildung: Drei einfache, erklärbare Prüfungen decken die häufigsten
Backup-Risiken ab: veraltet, beschädigt, nie getestet.*

## Bezug zu Datenschutz und Grundschutz

Sicherungen enthalten auch personenbezogene und vertrauliche Daten. Sie
unterliegen denselben Schutz- und Löschanforderungen wie der Produktivbestand
(siehe [07 Datenschutz und Grundschutz](07_datenschutz_grundschutz.md)):
verschlüsselte Ablage, Zugriffsschutz, und Berücksichtigung der Sicherungen bei
Löschkonzepten.
