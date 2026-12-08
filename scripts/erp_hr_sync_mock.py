#!/usr/bin/env python3
"""Mock-Abgleich: Nutzer/Kostenstellen aus einer HR-API gegen das DMS.

ZWECK
    Simuliert die Anbindung an ein HR-/Identity-System über REST. Statt eines
    echten Netzaufrufs wird eine lokale Mock-Antwort gelesen
    (beispiele/hr_api_export.json). Das Skript vergleicht den HR-Soll-Stand mit
    dem aktuellen DMS-Rollenstand (governance/rollen.yaml -> zuordnungen) und
    zeigt, welche Aktionen ein Sync auslösen würde: anlegen, aktualisieren,
    deaktivieren.

WARUM
    Nutzerkonten und Kostenstellen sollten aus dem führenden HR-System
    folgen, nicht doppelt gepflegt werden. Dieses Skript zeigt den Abgleich
    als einfachen REST-Client in Python.

GRENZEN
    - Kein echter Netzaufruf. Die Funktion hr_daten_laden() kapselt die Quelle;
      im Echtbetrieb stünde dort ein requests.get(HR_API_URL) mit Auth.
    - SOAP wird bewusst NICHT implementiert. Falls das HR-System nur SOAP böte,
      wäre das ein rein konzeptioneller Punkt (siehe docs/05_integrationen.md).
    - Reiner Trockenlauf: es werden keine Konten geändert.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml  # nur zum Lesen des DMS-Iststands; die HR-Seite nutzt json (stdlib)

BASIS = Path(__file__).resolve().parent.parent
STANDARD_HR = BASIS / "beispiele" / "hr_api_export.json"
STANDARD_ROLLEN = BASIS / "governance" / "rollen.yaml"


def hr_daten_laden(pfad: Path) -> dict[str, dict]:
    """Mock des REST-Aufrufs. Echtbetrieb: requests.get(HR_API_URL).json()."""
    daten = json.loads(pfad.read_text(encoding="utf-8"))
    return {m["nutzer"]: m for m in daten["mitarbeitende"]}


def dms_stand_laden(pfad: Path) -> dict[str, dict]:
    modell = yaml.safe_load(pfad.read_text(encoding="utf-8"))
    return {z["nutzer"]: z for z in modell.get("zuordnungen", [])}


def berechne_aktionen(hr: dict[str, dict], dms: dict[str, dict]) -> list[str]:
    aktionen: list[str] = []

    for nutzer, satz in hr.items():
        if satz["status"] != "aktiv":
            if nutzer in dms:
                aktionen.append(f"DEAKTIVIEREN  {nutzer}: in HR '{satz['status']}', im DMS noch aktiv.")
            continue

        if nutzer not in dms:
            aktionen.append(
                f"ANLEGEN       {nutzer}: neu aus HR ({satz['einrichtung']}, "
                f"Rolle-Soll {satz['rolle_soll']})."
            )
            continue

        # Vorhanden: auf Abweichungen bei Einrichtung/Rolle prüfen.
        ist = dms[nutzer]
        abweichungen = []
        if ist.get("einrichtung") != satz["einrichtung"]:
            abweichungen.append(f"Einrichtung {ist.get('einrichtung')} -> {satz['einrichtung']}")
        if ist.get("rolle") != satz["rolle_soll"]:
            abweichungen.append(f"Rolle {ist.get('rolle')} -> {satz['rolle_soll']}")
        if abweichungen:
            aktionen.append(f"AKTUALISIEREN {nutzer}: " + "; ".join(abweichungen))

    # Im DMS vorhanden, aber in HR unbekannt: verwaiste Konten melden.
    for nutzer in dms:
        if nutzer not in hr:
            aktionen.append(f"PRÜFEN        {nutzer}: im DMS, aber nicht in HR gefunden.")

    return aktionen


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Mock-Sync HR-API gegen DMS-Rollenstand (Trockenlauf)."
    )
    parser.add_argument("--hr", type=Path, default=STANDARD_HR,
                        help="HR-Mock-JSON (Standard: beispiele/hr_api_export.json).")
    parser.add_argument("--rollen", type=Path, default=STANDARD_ROLLEN,
                        help="DMS-Rollen (Standard: governance/rollen.yaml).")
    args = parser.parse_args(argv)

    for pfad in (args.hr, args.rollen):
        if not pfad.exists():
            print(f"Datei nicht gefunden: {pfad}")
            return 2

    hr = hr_daten_laden(args.hr)
    dms = dms_stand_laden(args.rollen)
    aktionen = berechne_aktionen(hr, dms)

    print("HR-DMS-Abgleich (Mock, Trockenlauf)")
    print(f"HR-Datensätze: {len(hr)}, DMS-Zuordnungen: {len(dms)}\n")
    if not aktionen:
        print("Keine Abweichungen. DMS ist synchron zum HR-Sollstand.")
    else:
        for a in aktionen:
            print(f"  {a}")
    print("\nHinweis: reiner Trockenlauf, keine Konten verändert.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
