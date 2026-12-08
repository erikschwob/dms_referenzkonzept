# Spickzettel: Dateinamen im DMS

*Zum Ausdrucken und an den Monitor kleben.*

## Das Schema

```
YYYY-MM-DD_typ_thema_vX
```

| Teil | Regel | Beispiel |
|---|---|---|
| Datum | Jahr-Monat-Tag, mit führenden Nullen | `2026-07-01` |
| Typ | Dokumenttyp, klein | `rechnung` |
| Thema | kurz, klein, mit `_` statt Leerzeichen | `bueromaterial` |
| Version | beginnt bei `v1` | `v1` |

**Fertig:** `2026-07-01_rechnung_bueromaterial_v1.pdf`

## Erlaubte Dokumenttypen

`rechnung`, `vertrag`, `bestellung`, `pruefungsakte`,
`immatrikulationsunterlage`, `berufungsakte`, `sitzungsprotokoll`,
`dienstreiseantrag`, `personaldokument`, `drittmittelbescheid`

## Häufige Fehler

| Falsch | Richtig | Warum |
|---|---|---|
| `Rechnung Büro.pdf` | `2026-07-01_rechnung_buero_v1.pdf` | kein Datum, Leerzeichen, Großbuchstaben |
| `2026-7-1_...` | `2026-07-01_...` | führende Nullen fehlen |
| `..._flugblatt_...` | erlaubten Typ wählen | unbekannter Dokumenttyp |
| `..._rechnung_buero.pdf` | `..._v1.pdf` | Versionssuffix fehlt |

## Tipp

Unsicher, ob ein Name passt? Die DMS-Administration prüft Namen automatisch beim
Import. Bei einem Verstoß kommt das Dokument in einen Prüfordner statt in den
Bestand, nichts geht verloren.
