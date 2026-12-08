#!/usr/bin/env python3
"""Erzeugt Kennzahlen aus den Dokument-Metadaten (pandas).

ZWECK
    Liest die Beispiel-Metadaten (beispiele/dokumente_metadaten.csv) und
    erstellt einen kompakten Kennzahlenbericht: Bestand gesamt, Verteilung nach
    Dokumenttyp und Einrichtung, Zugänge je Jahr, Durchschnittsalter und die
    Zahl der Dokumente, deren Aufbewahrungsfrist erreicht ist.

WARUM
    Wer ein DMS betreibt, muss den Bestand steuern können: Wo wächst was, wo
    steht Archivierung an, wie verteilt sich die Last auf die Einrichtungen.
    Solche Kennzahlen sind die Grundlage für Kapazitäts- und
    Aufbewahrungsplanung und für Berichte an die Leitung.

GRENZEN
    - Arbeitet auf einer CSV-Beispieldatei, nicht auf einer Live-Datenbank.
    - Im Echtbetrieb käme die Datenbasis aus der DMS-API oder direkt aus der
      Index-Datenbank; die Auswertungslogik bliebe gleich.
    - 'Frist erreicht' ist eine rechnerische Einschätzung (erstellt_am +
      aufbewahrung_jahre < heute), keine rechtsverbindliche Löschentscheidung.
      Der Wert 99 bedeutet 'dauerhaft' und wird nie als fällig gezählt.
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

import pandas as pd

STANDARD_EINGABE = Path(__file__).resolve().parent.parent / "beispiele" / "dokumente_metadaten.csv"
DAUERHAFT = 99


def lade_daten(pfad: Path) -> pd.DataFrame:
    df = pd.read_csv(pfad, parse_dates=["erstellt_am"])
    df["jahr"] = df["erstellt_am"].dt.year
    heute = pd.Timestamp(date.today())
    df["alter_jahre"] = ((heute - df["erstellt_am"]).dt.days / 365.25).round(1)

    def _frist_erreicht(row: pd.Series) -> bool:
        if row["aufbewahrung_jahre"] == DAUERHAFT:
            return False
        faellig = row["erstellt_am"] + pd.DateOffset(years=int(row["aufbewahrung_jahre"]))
        return faellig < heute

    df["frist_erreicht"] = df.apply(_frist_erreicht, axis=1)
    return df


def abschnitt(titel: str) -> str:
    linie = "-" * len(titel)
    return f"\n{titel}\n{linie}"


def erzeuge_bericht(df: pd.DataFrame) -> str:
    zeilen: list[str] = []
    zeilen.append("DMS-Kennzahlenbericht (Universität Musterstadt)")
    zeilen.append(f"Stand: {date.today().isoformat()}")
    zeilen.append(f"Dokumente gesamt: {len(df)}")

    zeilen.append(abschnitt("Bestand nach Dokumenttyp"))
    for typ, n in df["dokumenttyp"].value_counts().items():
        zeilen.append(f"  {typ:<28} {n:>4}")

    zeilen.append(abschnitt("Bestand nach Einrichtung"))
    for einr, n in df["einrichtung"].value_counts().items():
        zeilen.append(f"  {einr:<28} {n:>4}")

    zeilen.append(abschnitt("Zugänge je Jahr"))
    for jahr, n in df["jahr"].value_counts().sort_index().items():
        zeilen.append(f"  {jahr:<28} {n:>4}")

    zeilen.append(abschnitt("Alter"))
    zeilen.append(f"  Durchschnittsalter (Jahre): {df['alter_jahre'].mean():.1f}")
    zeilen.append(f"  ältestes Dokument (Jahre): {df['alter_jahre'].max():.1f}")

    zeilen.append(abschnitt("Aufbewahrung"))
    faellig = int(df["frist_erreicht"].sum())
    dauerhaft = int((df["aufbewahrung_jahre"] == DAUERHAFT).sum())
    zeilen.append(f"  Frist erreicht (Prüfung Archivierung/Löschung): {faellig}")
    zeilen.append(f"  dauerhaft aufzubewahren (archivwürdig):          {dauerhaft}")

    return "\n".join(zeilen) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Erzeugt einen Kennzahlenbericht aus DMS-Metadaten."
    )
    parser.add_argument(
        "eingabe",
        nargs="?",
        type=Path,
        default=STANDARD_EINGABE,
        help="CSV mit Metadaten (Standard: beispiele/dokumente_metadaten.csv).",
    )
    parser.add_argument(
        "--ausgabe",
        type=Path,
        default=None,
        help="Optional: Pfad, in den der Bericht zusätzlich geschrieben wird.",
    )
    args = parser.parse_args(argv)

    if not args.eingabe.exists():
        print(f"Eingabedatei nicht gefunden: {args.eingabe}")
        return 2

    df = lade_daten(args.eingabe)
    bericht = erzeuge_bericht(df)
    print(bericht)

    if args.ausgabe:
        args.ausgabe.parent.mkdir(parents=True, exist_ok=True)
        args.ausgabe.write_text(bericht, encoding="utf-8")
        print(f"Bericht geschrieben nach: {args.ausgabe}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
