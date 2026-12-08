#!/usr/bin/env bash
# Baut die Präsentation mit pdflatex (zweimal, für Inhaltsverzeichnis/Fußzeilen).
# Aufruf: ./build.sh
set -euo pipefail

TEX="projekt-praesentation.tex"

if ! command -v pdflatex >/dev/null 2>&1; then
  echo "pdflatex nicht gefunden. Bitte TeX Live oder MacTeX installieren." >&2
  exit 1
fi

cd "$(dirname "$0")"
pdflatex --interaction=nonstopmode --halt-on-error "$TEX"
pdflatex --interaction=nonstopmode --halt-on-error "$TEX"
echo "Fertig: projekt-praesentation.pdf"
