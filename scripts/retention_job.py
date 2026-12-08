#!/usr/bin/env python3
"""Ermittelt Dokumente, deren Aufbewahrungsfrist erreicht ist.

ZWECK
    Geht die Dokument-Metadaten durch und ermittelt, welche Dokumente ihre
    Aufbewahrungsfrist (erstellt_am + aufbewahrung_jahre) erreicht haben. Es
    erzeugt eine Vorschlagsliste für Archivierung bzw. Löschung. Es löscht
    selbst nichts.

WARUM
    Aufbewahrungs- und Löschfristen sind rechtlich und aus Datenschutzsicht
    (DSGVO, Grundsatz der Speicherbegrenzung) verpflichtend. Ein
    nachvollziehbarer, wiederholbarer Job stellt sicher, dass Fristen nicht
    übersehen werden. Die eigentliche Entscheidung bleibt beim Menschen
    (Vier-Augen-Prinzip mit dem Justiziariat, siehe workflows.yaml).

GRENZEN
    - Standardbibliothek only (csv, datetime): kein pandas nötig.
    - Der Job schlägt nur vor. Löschung/Archivierung erfolgt erst nach
      fachlicher Bestätigung im Workflow 'aufbewahrung_und_archivierung'.
    - aufbewahrung_jahre == 99 bedeutet 'dauerhaft': nie zur Löschung, aber
      Übergabe ans Archiv, sobald der Vorgang abgeschlossen ist.
    - Im Echtbetrieb liefe der Job zeitgesteuert und schriebe das Ergebnis in
      ein Ticket/Protokoll statt auf die Konsole.
"""

from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path

STANDARD_EINGABE = Path(__file__).resolve().parent.parent / "beispiele" / "dokumente_metadaten.csv"
DAUERHAFT = 99


def _jahre_addieren(start: date, jahre: int) -> date:
    """Addiert Jahre auf ein Datum; fängt den 29.02. sauber ab."""
    try:
        return start.replace(year=start.year + jahre)
    except ValueError:
        # 29. Februar auf ein Nicht-Schaltjahr: auf den 28. setzen.
        return start.replace(year=start.year + jahre, day=28)


def pruefe(zeile: dict, stichtag: date) -> dict:
    erstellt = date.fromisoformat(zeile["erstellt_am"])
    jahre = int(zeile["aufbewahrung_jahre"])
    dauerhaft = jahre == DAUERHAFT
    faellig_am = None if dauerhaft else _jahre_addieren(erstellt, jahre)
    frist_erreicht = (faellig_am is not None) and (faellig_am <= stichtag)

    if dauerhaft:
        empfehlung = "archivwürdig (99) -> an das Universitätsarchiv übergeben"
    elif frist_erreicht:
        empfehlung = "Frist erreicht -> zur Löschung vorschlagen"
    else:
        empfehlung = "aufbewahren"

    return {
        "dokument_id": zeile["dokument_id"],
        "dateiname": zeile["dateiname"],
        "faellig_am": "-" if faellig_am is None else faellig_am.isoformat(),
        "frist_erreicht": frist_erreicht,
        "empfehlung": empfehlung,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Ermittelt Dokumente mit erreichter Aufbewahrungsfrist "
        "(Vorschlagsliste, ohne zu löschen)."
    )
    parser.add_argument(
        "eingabe",
        nargs="?",
        type=Path,
        default=STANDARD_EINGABE,
        help="CSV mit Metadaten (Standard: beispiele/dokumente_metadaten.csv).",
    )
    parser.add_argument(
        "--stichtag",
        type=date.fromisoformat,
        default=date.today(),
        help="Stichtag YYYY-MM-DD (Standard: heute).",
    )
    parser.add_argument(
        "--nur-faellig",
        action="store_true",
        help="Nur Dokumente mit erreichter Frist ausgeben.",
    )
    args = parser.parse_args(argv)

    if not args.eingabe.exists():
        print(f"Eingabedatei nicht gefunden: {args.eingabe}")
        return 2

    with args.eingabe.open(encoding="utf-8", newline="") as fh:
        zeilen = list(csv.DictReader(fh))

    ergebnisse = [pruefe(z, args.stichtag) for z in zeilen]
    faellige = [e for e in ergebnisse if e["frist_erreicht"]]

    print(f"Retention-Prüfung, Stichtag {args.stichtag.isoformat()}")
    print(f"Geprüft: {len(ergebnisse)} Dokumente, Frist erreicht: {len(faellige)}\n")

    anzuzeigen = faellige if args.nur_faellig else ergebnisse
    for e in anzuzeigen:
        markierung = ">>" if e["frist_erreicht"] else "  "
        print(f"{markierung} {e['dokument_id']}  fällig {e['faellig_am']:<12}  {e['dateiname']}")
        print(f"     {e['empfehlung']}")

    print("\nHinweis: keine Löschung/Archivierung ausgeführt. Drei mögliche "
          "Ausgänge je Dokument (Frist verlängern / an das Universitätsarchiv "
          "übergeben / löschen) entscheidet das Justiziariat im Vier-Augen-Prinzip.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
