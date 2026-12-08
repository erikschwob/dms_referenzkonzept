# Prozess: Immatrikulationsunterlagen

Ein studentischer Kernprozess mit hohem Volumen und erhöhtem Datenschutzbedarf.

## Ist-Situation und Problem

Zu jeder Einschreibung gehören Nachweise (Hochschulzugangsberechtigung,
Identität, Krankenversicherung, ggf. Sprachnachweise). Ohne strukturiertes DMS:

- Papierakten binden Platz und sind schwer parallel bearbeitbar.
- Sensible personenbezogene Daten liegen ungleichmäßig geschützt.
- Löschfristen nach Exmatrikulation werden nicht systematisch überwacht.

**Kernproblem:** hohes Volumen sensibler Unterlagen ohne durchgängige
Schutz- und Fristensteuerung.

## Soll-Prozess

```mermaid
flowchart TD
    START([Bewerbung/Einschreibung]) --> UPLOAD[Nachweise werden erfasst]
    UPLOAD --> CLASS[Typ = immatrikulationsunterlage<br/>Vertraulichkeit = vertraulich]
    CLASS --> PRUEF{Vollständig & gültig?}
    PRUEF -- nein --> NACH[Nachforderung an Studierende:n]
    NACH --> UPLOAD
    PRUEF -- ja --> AKTE[Studierendenakte im DMS]
    AKTE --> STATUS[Status = abgelegt<br/>Zugriff nur Studierendensekretariat]
    STATUS --> EXMAT{Exmatrikulation erfolgt?}
    EXMAT -- ja --> FRIST[Aufbewahrungsfrist startet<br/>5 Jahre Annahme]
    FRIST --> LOESCH[Retention-Prüfung nach Frist]
```

*Abbildung: Soll-Prozess Immatrikulation. Der Zugriff ist eng auf das
Studierendensekretariat begrenzt; die Löschfrist wird an die Exmatrikulation
gekoppelt.*

## Rollen und Zuständigkeiten

| Schritt | Rolle | Aufgabe |
|---|---|---|
| Erfassung/Prüfung | studierendensekretariat | Nachweise prüfen, Akte führen |
| Datenschutzaufsicht | Datenschutzbeauftragte:r | Fristen und Zugriffe stichprobenhaft prüfen |
| Fristenvollzug | dms_administrator + justiziariat | Löschung nach Bestätigung |

## Automatisierungspotenzial

- Automatische Vollständigkeitsprüfung anhand einer Checkliste je Studiengang.
- Friststeuerung: Löschfrist beginnt automatisch mit dem Exmatrikulationsdatum.
- Standardisierte Nachforderungs-Vorlagen.

## Datenschutzbezug

Dieser Prozess ist der stärkste Anwendungsfall für das Löschkonzept in
[07 Datenschutz und Grundschutz](../07_datenschutz_grundschutz.md): sensible
Daten, klare Zweckbindung, definierte Speicherbegrenzung.

## Kennzahlen

- Anteil vollständiger Ersteinreichungen.
- Durchlaufzeit bis zur vollständigen Akte.
- Zahl fälliger Löschungen je Semester.
