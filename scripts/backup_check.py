#!/usr/bin/env python3
"""Prüft Alter und Integrität der Datensicherungen (illustrativ).

ZWECK
    Liest ein Backup-Manifest (beispiele/backups_manifest.csv) und prüft je
    Sicherung: Wie alt ist sie? Ist die Prüfsumme in Ordnung? Wann wurde
    zuletzt ein Restore getestet? Es gibt Alarme aus, wenn die jüngste
    Vollsicherung zu alt ist, eine Prüfsumme fehlschlägt oder der letzte
    Restore-Test zu lange her ist.

WARUM
    Eine Datensicherung ist nur so gut wie ihr letzter erfolgreicher
    Wiederherstellungstest. Ich betreibe privat eine mehrstufige Sicherung
    (3-2-1) für mein Paperless-ngx real; diese Prüfidee ist daraus abgeleitet
    und auf das Uni-Setting übertragen (siehe docs/06_datensicherung.md).

GRENZEN
    - Arbeitet auf einem Manifest, nicht auf echten Backup-Medien.
    - Im Echtbetrieb kämen die Werte aus der Backup-Software (z. B. Restic,
      Borg, Veeam) bzw. deren API/Logs; die Bewertungslogik bliebe gleich.
    - Schwellenwerte sind Annahmen und per Argument anpassbar.
"""

from __future__ import annotations

import argparse
import csv
from datetime import date, datetime
from pathlib import Path

STANDARD_EINGABE = Path(__file__).resolve().parent.parent / "beispiele" / "backups_manifest.csv"


def _als_datum(wert: str) -> date:
    # Akzeptiert sowohl reines Datum als auch ISO-Zeitstempel.
    return datetime.fromisoformat(wert).date()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Prüft Backup-Alter, Prüfsummen und Restore-Test (illustrativ)."
    )
    parser.add_argument("eingabe", nargs="?", type=Path, default=STANDARD_EINGABE,
                        help="Backup-Manifest CSV (Standard: beispiele/backups_manifest.csv).")
    parser.add_argument("--max-alter-tage", type=int, default=2,
                        help="Warnschwelle: max. Alter der jüngsten Vollsicherung (Standard 2).")
    parser.add_argument("--max-restore-test-tage", type=int, default=90,
                        help="Warnschwelle: max. Alter des letzten Restore-Tests (Standard 90).")
    parser.add_argument("--stichtag", type=date.fromisoformat, default=date.today(),
                        help="Stichtag YYYY-MM-DD (Standard: heute).")
    args = parser.parse_args(argv)

    if not args.eingabe.exists():
        print(f"Eingabedatei nicht gefunden: {args.eingabe}")
        return 2

    with args.eingabe.open(encoding="utf-8", newline="") as fh:
        eintraege = list(csv.DictReader(fh))

    heute = args.stichtag
    alarme: list[str] = []

    print(f"Backup-Prüfung, Stichtag {heute.isoformat()}\n")

    # 1) Prüfsummen und Restore-Tests je Eintrag.
    letzter_restore: date | None = None
    for e in eintraege:
        erstellt = _als_datum(e["erstellt_am"])
        alter = (heute - erstellt).days
        pruefsumme_ok = e["pruefsumme_ok"].strip().lower() == "ja"
        print(f"  {e['backup_id']:<24} {e['typ']:<14} {alter:>4} Tage alt  "
              f"Prüfsumme: {'ok' if pruefsumme_ok else 'FEHLER'}")
        if not pruefsumme_ok:
            alarme.append(f"Prüfsumme fehlgeschlagen: {e['backup_id']}")
        if e.get("letzter_restore_test"):
            rt = _als_datum(e["letzter_restore_test"])
            if letzter_restore is None or rt > letzter_restore:
                letzter_restore = rt

    # 2) Alter der jüngsten Vollsicherung.
    vollsicherungen = [
        _als_datum(e["erstellt_am"]) for e in eintraege if e["typ"] == "vollsicherung"
    ]
    if vollsicherungen:
        juengste = max(vollsicherungen)
        alter = (heute - juengste).days
        print(f"\n  Jüngste Vollsicherung: {juengste.isoformat()} ({alter} Tage alt)")
        if alter > args.max_alter_tage:
            alarme.append(
                f"Jüngste Vollsicherung {alter} Tage alt (> {args.max_alter_tage})."
            )
    else:
        alarme.append("Keine Vollsicherung im Manifest gefunden.")

    # 3) Letzter Restore-Test.
    if letzter_restore is None:
        alarme.append("Kein Restore-Test dokumentiert.")
    else:
        tage = (heute - letzter_restore).days
        print(f"  Letzter Restore-Test:  {letzter_restore.isoformat()} ({tage} Tage her)")
        if tage > args.max_restore_test_tage:
            alarme.append(
                f"Letzter Restore-Test {tage} Tage her (> {args.max_restore_test_tage})."
            )

    print()
    if alarme:
        print("ALARME:")
        for a in alarme:
            print(f"  [!] {a}")
    else:
        print("Alles im grünen Bereich.")

    return 1 if alarme else 0


if __name__ == "__main__":
    raise SystemExit(main())
