#!/usr/bin/env python3
"""Prüft Dateinamen gegen die Namenskonvention des DMS.

ZWECK
    Die Universität Musterstadt legt Dokumente nach dem Schema
        YYYY-MM-DD_typ_thema_vX(.ext)
    ab (siehe docs/02_governance.md). Dieses Skript prüft eine Liste von
    Dateinamen gegen dieses Schema und meldet jeden Verstoß mit Begründung.
    Es eignet sich als Vorprüfung beim Import (Ingest) oder als
    Sammel-Check über einen Bestand.

WARUM
    Konsistente Namen sind die Grundlage für Auffindbarkeit, automatische
    Zuordnung von Dokumenttyp/Aufbewahrung und saubere Migrationen. Ein
    einfacher, erklärbarer Regex-Check fängt die häufigsten Fehler ab,
    bevor sie in den Bestand gelangen.

GRENZEN
    - Reine Namensprüfung. Der Dateiinhalt wird nicht geprüft.
    - Im Echtbetrieb würde diese Logik als Ingest-Hook der DMS-Engine laufen
      und abgelehnte Dokumente in einen Prüfordner leiten, statt sie nur zu
      melden.
    - Die Liste zulässiger Dokumenttypen ist hier bewusst eingebettet
      (Standardbibliothek, keine Abhängigkeit). Sie spiegelt
      governance/metadaten_schema.yaml und ist dort die führende Quelle.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

# Zulässige Dokumenttypen, gespiegelt aus governance/metadaten_schema.yaml.
ERLAUBTE_TYPEN = {
    "rechnung",
    "vertrag",
    "bestellung",
    "pruefungsakte",
    "immatrikulationsunterlage",
    "berufungsakte",
    "sitzungsprotokoll",
    "dienstreiseantrag",
    "personaldokument",
    "drittmittelbescheid",
}

# Grobstruktur: datum_typ_thema_vX(.ext). Feinprüfung von Datum/Typ danach.
MUSTER = re.compile(
    r"^(?P<datum>\d{4}-\d{2}-\d{2})_"
    r"(?P<typ>[a-z0-9]+)_"
    r"(?P<thema>[a-z0-9]+(?:_[a-z0-9]+)*)_"
    r"v(?P<version>\d+)"
    r"(?:\.[a-z0-9]+)?$"
)

STANDARD_EINGABE = Path(__file__).resolve().parent.parent / "beispiele" / "dateinamen_pruefung.txt"


def pruefe_namen(name: str) -> list[str]:
    """Gibt eine Liste von Verstößen zurück. Leere Liste bedeutet: gültig."""
    verstoesse: list[str] = []
    treffer = MUSTER.match(name)
    if not treffer:
        verstoesse.append(
            "Grundmuster verletzt (erwartet: YYYY-MM-DD_typ_thema_vX). "
            "Prüfe Trennzeichen, Kleinschreibung, Versionssuffix _vX und "
            "vermeide Leerzeichen."
        )
        return verstoesse

    # Datum feinprüfen.
    try:
        date.fromisoformat(treffer.group("datum"))
    except ValueError:
        verstoesse.append(f"Ungültiges Datum: {treffer.group('datum')}")

    # Dokumenttyp gegen Whitelist.
    typ = treffer.group("typ")
    if typ not in ERLAUBTE_TYPEN:
        verstoesse.append(
            f"Unbekannter Dokumenttyp: '{typ}'. Zulässig: "
            + ", ".join(sorted(ERLAUBTE_TYPEN))
        )

    return verstoesse


def lies_namen(quelle: Path) -> list[str]:
    namen: list[str] = []
    for zeile in quelle.read_text(encoding="utf-8").splitlines():
        zeile = zeile.strip()
        if not zeile or zeile.startswith("#"):
            continue
        namen.append(zeile)
    return namen


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Prüft Dateinamen gegen die DMS-Namenskonvention "
        "(YYYY-MM-DD_typ_thema_vX)."
    )
    parser.add_argument(
        "eingabe",
        nargs="?",
        type=Path,
        default=STANDARD_EINGABE,
        help="Textdatei mit einem Dateinamen pro Zeile "
        "(Standard: beispiele/dateinamen_pruefung.txt).",
    )
    parser.add_argument(
        "--nur-fehler",
        action="store_true",
        help="Nur Verstöße ausgeben, gültige Namen unterdrücken.",
    )
    args = parser.parse_args(argv)

    if not args.eingabe.exists():
        print(f"Eingabedatei nicht gefunden: {args.eingabe}", file=sys.stderr)
        return 2

    namen = lies_namen(args.eingabe)
    anzahl_ok = 0
    anzahl_fehler = 0

    print(f"Prüfe {len(namen)} Dateinamen aus {args.eingabe.name}\n")
    for name in namen:
        verstoesse = pruefe_namen(name)
        if verstoesse:
            anzahl_fehler += 1
            print(f"[FEHLER] {name}")
            for v in verstoesse:
                print(f"         - {v}")
        else:
            anzahl_ok += 1
            if not args.nur_fehler:
                print(f"[OK]     {name}")

    print("\nZusammenfassung:")
    print(f"  gültig:     {anzahl_ok}")
    print(f"  fehlerhaft: {anzahl_fehler}")

    # Exit-Code 1, wenn Verstöße vorliegen (nützlich für CI/Ingest-Gate).
    return 1 if anzahl_fehler else 0


if __name__ == "__main__":
    raise SystemExit(main())
