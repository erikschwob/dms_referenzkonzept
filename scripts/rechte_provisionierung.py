#!/usr/bin/env python3
"""Trockenlauf: leitet aus rollen.yaml die zu setzenden Rechte je Nutzer ab.

ZWECK
    Liest das RBAC-Modell (governance/rollen.yaml) und die Nutzer-Zuordnungen
    und zeigt, welche Rechte und welchen Scope jeder Nutzer laut Rolle erhalten
    würde. Standardmäßig ein reiner Trockenlauf (--dry-run): es wird nichts
    verändert, nur ausgegeben.

WARUM
    Benutzer- und Rechteverwaltung ist Kern jedes DMS. Rechte sollten nicht
    einzeln per Hand vergeben werden, sondern reproduzierbar aus einem
    versionierten Rollenmodell folgen (Least Privilege, nachvollziehbar,
    auditierbar). Dieses Skript macht sichtbar, was ein Provisionierungslauf
    tun würde, bevor er es tut.

GRENZEN
    - Spricht KEIN echtes System an. Ein Echtlauf würde die Rechte über die
      DMS-/Identity-API setzen; diese Stelle ist bewusst als TODO markiert.
    - Konfliktlogik (bestehende abweichende Rechte) ist hier nicht abgebildet.
    - Der --apply-Modus existiert nur als Platzhalter, der erklärt, was
      passieren würde, und bewusst nichts ausführt.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

STANDARD_ROLLEN = Path(__file__).resolve().parent.parent / "governance" / "rollen.yaml"


def lade_modell(pfad: Path) -> dict:
    with pfad.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def plane_provisionierung(modell: dict) -> list[dict]:
    rollen = modell.get("rollen", {})
    plan: list[dict] = []
    for zuordnung in modell.get("zuordnungen", []):
        rollenname = zuordnung["rolle"]
        rolle = rollen.get(rollenname)
        if rolle is None:
            plan.append(
                {
                    "nutzer": zuordnung["nutzer"],
                    "fehler": f"Rolle '{rollenname}' ist in rollen.yaml nicht definiert.",
                }
            )
            continue
        plan.append(
            {
                "nutzer": zuordnung["nutzer"],
                "rolle": rollenname,
                "einrichtung": zuordnung["einrichtung"],
                "scope": rolle["scope"],
                "rechte": rolle["rechte"],
            }
        )
    return plan


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Trockenlauf der RBAC-Provisionierung aus rollen.yaml."
    )
    parser.add_argument(
        "--rollen",
        type=Path,
        default=STANDARD_ROLLEN,
        help="Pfad zur rollen.yaml (Standard: governance/rollen.yaml).",
    )
    gruppe = parser.add_mutually_exclusive_group()
    gruppe.add_argument(
        "--dry-run",
        action="store_true",
        default=True,
        help="Nur anzeigen, nichts ändern (Standard).",
    )
    gruppe.add_argument(
        "--apply",
        action="store_true",
        help="Platzhalter: würde die Rechte setzen. Führt bewusst nichts aus.",
    )
    args = parser.parse_args(argv)

    if not args.rollen.exists():
        print(f"Rollen-Datei nicht gefunden: {args.rollen}")
        return 2

    modell = lade_modell(args.rollen)
    plan = plane_provisionierung(modell)

    modus = "APPLY (Platzhalter, ohne Wirkung)" if args.apply else "DRY-RUN"
    print(f"RBAC-Provisionierung, Modus: {modus}")
    print(f"Rollenmodell: {args.rollen.name} (Version {modell.get('schema_version', '?')})\n")

    for eintrag in plan:
        if "fehler" in eintrag:
            print(f"[!] {eintrag['nutzer']}: {eintrag['fehler']}")
            continue
        print(f"Nutzer: {eintrag['nutzer']}")
        print(f"  Rolle:       {eintrag['rolle']}")
        print(f"  Einrichtung: {eintrag['einrichtung']}")
        print(f"  Scope:       {eintrag['scope']}")
        print(f"  Rechte:      {', '.join(eintrag['rechte'])}")
        if args.apply:
            # TODO(Echtbetrieb): hier den Aufruf an die DMS-/Identity-API setzen,
            # z. B. PATCH /api/users/{id}/permissions. Bewusst nicht implementiert.
            print("  -> Echtlauf würde diese Rechte via API setzen (nicht ausgeführt).")
        print()

    fehler = sum(1 for e in plan if "fehler" in e)
    print(f"Geplante Nutzer: {len(plan) - fehler}, Probleme: {fehler}")
    return 1 if fehler else 0


if __name__ == "__main__":
    raise SystemExit(main())
