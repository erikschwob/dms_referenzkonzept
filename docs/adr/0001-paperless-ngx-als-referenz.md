# ADR 0001: Paperless-ngx als Engine-Referenz

**Status:** angenommen
**Datum:** 2026-07-01

## Kontext

Das Referenzkonzept braucht eine konkrete DMS-Engine als Bezugspunkt, damit
Architektur, Ingest, Volltextsuche und Workflows nicht abstrakt bleiben. Die
Referenz soll aus eigener Praxis bekannt sein.

## Entscheidung

Als Engine-Referenz dient **Paperless-ngx**, ein quelloffenes DMS, das der Autor
privat produktiv betreibt.

## Begründung

- Belegbare eigene Betriebserfahrung (OCR, Volltext, E-Mail-Ingest, Backup).
- Quelloffen, keine Lizenzkosten, aktive Community.
- Deckt den funktionalen Kern eines DMS ab.

## Konsequenzen

- Beispiele und Metadatenfelder orientieren sich am Paperless-Modell
  (Korrespondent, Dokumenttyp, Tags).
- Grenzen sind offen benannt: kein spezialisiertes Verwaltungs-Fachverfahren,
  Fragen wie Hochverfügbarkeit und Mandantenfähigkeit wären gesondert zu prüfen.

## Verworfene Alternativen

- **Kommerzielles Enterprise-DMS:** nicht belegbar aus eigener Praxis, Fokus läge
  auf Marketing-Features statt auf erklärbarem Konzept.
- **Rein abstrakt ohne Engine:** weniger konkret, schwerer zu erklären.
