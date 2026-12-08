# ADR 0003: Illustrative Skripte statt lauffähigem Deployment

**Status:** angenommen
**Datum:** 2026-07-01

## Kontext

Das Repo soll das Konzept an konkreten Beispielen zeigen, ohne ein
Produktivsystem zu betreiben. Der Code soll leicht nachvollziehbar sein.

## Entscheidung

Die Skripte sind **illustrativ**: Sie laufen auf mitgelieferten Beispieldaten in
[beispiele/](../../beispiele/), sprechen keine echten Systeme an und sind bewusst
klein und lesbar. Ein lauffähiges Deployment (z. B. docker-compose) ist als
optionale Ausbaustufe markiert und nicht Teil des MVP.

## Begründung

- Lesbarkeit vor Umfang: Kleiner, klarer Code ist leichter zu prüfen.
- Beispieldaten machen die Skripte sofort nachvollziehbar reproduzierbar.
- Der Fokus bleibt auf Konzept, Governance und Prozessen.

## Konsequenzen

- Jedes Skript hat einen Docstring mit „Zweck, Warum, Grenzen" und einen
  Abschnitt, was im Echtbetrieb anders wäre.
- Netz- und Schreibzugriffe auf echte Systeme sind bewusst durch Mocks und
  Trockenläufe ersetzt.

## Verworfene Alternativen

- **Voll deploytes DMS:** verlässt den Konzept-Fokus, schwerer zu warten, ohne das
  Konzept besser zu zeigen.
