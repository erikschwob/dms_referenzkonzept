# ADR 0002: RBAC mit Trennung nach Einrichtung

**Status:** angenommen
**Datum:** 2026-07-01

## Kontext

Ein DMS braucht eine geregelte Benutzer- und Rechteverwaltung. Eine Universität besteht aus
Fakultäten und zentralen Einrichtungen mit teils sensiblen Unterlagen. Das
Zugriffsmodell muss verständlich, sicher und pflegbar sein.

## Entscheidung

Rollenbasierte Zugriffssteuerung (RBAC) nach **Least Privilege**, mit
Standard-Scope „eigene Einrichtung" und wenigen übergreifenden Rollen
(Justiziariat, Revision, DMS-Administration).

## Begründung

- Rollen sind reproduzierbar vergeb- und entziehbar, Einzelrechte nicht.
- Trennung nach Einrichtung entspricht der realen Organisationsstruktur.
- Kein operatives „löschen"-Recht schützt vor unkontrolliertem Datenverlust.

## Konsequenzen

- Rollen und Rechte liegen versioniert in
  [governance/rollen.yaml](../../governance/rollen.yaml).
- Provisionierung erfolgt reproduzierbar über
  [rechte_provisionierung.py](../../scripts/rechte_provisionierung.py).
- Rollenzuweisung folgt möglichst dem führenden HR-System.

## Verworfene Alternativen

- **Rechte direkt an Personen:** nicht auditierbar, fehleranfällig.
- **Voller Zugriff für Admins auf alle Inhalte:** verletzt Least Privilege und
  Datenschutz.
