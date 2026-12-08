# Baut die Präsentation mit pdflatex (zweimal, für Inhaltsverzeichnis/Fußzeilen).
# Aufruf: ./build.ps1
$ErrorActionPreference = "Stop"
$tex = "projekt-praesentation.tex"

$pdflatex = (Get-Command pdflatex -ErrorAction SilentlyContinue)
if (-not $pdflatex) {
    Write-Error "pdflatex nicht gefunden. Bitte MiKTeX oder TeX Live installieren."
    exit 1
}

Push-Location $PSScriptRoot
try {
    pdflatex --interaction=nonstopmode --halt-on-error $tex
    pdflatex --interaction=nonstopmode --halt-on-error $tex
    Write-Host "Fertig: projekt-praesentation.pdf"
}
finally {
    Pop-Location
}
