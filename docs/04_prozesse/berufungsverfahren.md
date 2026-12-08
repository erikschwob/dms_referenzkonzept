# Prozess: Berufungsverfahren

Ein Verfahren mit hohem Schutzbedarf, langer Aufbewahrung und starker
Rechtsbindung. Das DMS unterstützt hier die geordnete, vertrauliche Aktenführung,
nicht das Fachverfahren selbst.

## Ist-Situation und Problem

Berufungsverfahren erzeugen sensible Unterlagen (Bewerbungen, Gutachten,
Protokolle der Kommission). Ohne strukturiertes DMS:

- verteilte Ablage erschwert den geschützten, aber vollständigen Zugriff der
  Kommission,
- Nachweisbarkeit eines ordnungsgemäßen Verfahrens ist aufwändig,
- lange Aufbewahrungsfristen (Annahme 30 Jahre) sind manuell kaum sicher zu
  steuern.

**Kernproblem:** vertrauliche, rechtlich sensible Akten über lange Zeiträume
geordnet und nachweisbar führen.

## Soll-Prozess

```mermaid
flowchart TD
    START([Verfahren eröffnet]) --> ANLAGE[Aktenrahmen anlegen<br/>Vertraulichkeit = vertraulich]
    ANLAGE --> ZUGRIFF[Zugriff auf Kommission beschränken]
    ZUGRIFF --> SAMMEL[Bewerbungen, Gutachten,<br/>Protokolle ablegen]
    SAMMEL --> RECHT[Justiziariat prüft<br/>Verfahrensdokumentation]
    RECHT --> ABSCHLUSS{Verfahren abgeschlossen?}
    ABSCHLUSS -- nein --> SAMMEL
    ABSCHLUSS -- ja --> SCHLIESS[Akte schliessen<br/>Zugriff auf lesend reduzieren]
    SCHLIESS --> AUFB[Aufbewahrung 30 Jahre]
```

*Abbildung: Soll-Prozess Berufungsverfahren. Der Zugriff ist auf die Kommission
begrenzt und wird nach Abschluss auf lesend reduziert. Die maschinenlesbare
Ablaufdefinition steht in
[governance/workflows.yaml](../../governance/workflows.yaml).*

## Rollen und Zuständigkeiten

| Schritt | Rolle | Aufgabe |
|---|---|---|
| Anlage/Sammlung | einrichtungsadministration | Akte strukturieren, Zugriff setzen |
| Rechtsprüfung | justiziariat | Vollständigkeit und Verfahren prüfen |
| Abschluss | justiziariat | Akte schließen, Aufbewahrung setzen |

## Abgrenzung (wichtig)

Das eigentliche Berufungsverfahren wird in der Regel in einem Fachverfahren
geführt. Das DMS ist hier die **revisionssichere Ablage** mit geregeltem Zugriff,
nicht die Prozess-Engine des Verfahrens. Diese Abgrenzung verhindert
überzogene Erwartungen an das DMS.

## Automatisierungspotenzial

- Automatische Vertraulichkeitsstufe und Zugriffsbeschränkung bei Aktenanlage.
- Erinnerung an das Justiziariat vor Abschluss (Vollständigkeitscheck).
- Automatischer Wechsel auf Nur-Lese-Zugriff nach Verfahrensabschluss.

## Kennzahlen

- Durchlaufzeit je Verfahrensphase.
- Vollständigkeit der Verfahrensdokumentation bei Abschluss.
- Zahl offener Akten je Fakultät.
