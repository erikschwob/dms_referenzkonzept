# Projektpräsentation (LaTeX Beamer)

Eine Beamer-Präsentation, die das Gesamtprojekt erklärt: Ausgangslage, Zielbild,
Repo-Landkarte, Architektur, Anknüpfpunkte an vorhandene Systeme, drei Nutzungsszenarien,
Sicherheit und Ausblick.

- Quelle: [projekt-praesentation.tex](projekt-praesentation.tex)
- Ergebnis: `projekt-praesentation.pdf` (mitgeliefert, 14 Folien)

## Bauen

Die Präsentation baut mit **pdflatex** (zweimal ausführen, damit
Inhaltsverzeichnis und Fußzeilen stimmen). Sie nutzt bewusst nur
Beamer-Bordmittel und Standardpakete (`inputenc`, `fontenc`, `lmodern`,
`babel`), keine exotischen Fonts oder Pakete.

### Windows (PowerShell)

```powershell
./build.ps1
```

### Linux / macOS

```bash
./build.sh
```

### Manuell

```
pdflatex projekt-praesentation.tex
pdflatex projekt-praesentation.tex
```

## Voraussetzungen

- Eine TeX-Distribution mit `pdflatex`:
  - Windows: MiKTeX oder TeX Live,
  - Linux: TeX Live (`texlive-latex-recommended`, `texlive-lang-german`),
  - macOS: MacTeX.
- Fehlende Pakete lädt MiKTeX bei Bedarf automatisch nach.

## Bearbeiten in VS Code (optional)

Die Extension **LaTeX Workshop** (`James-Yu.latex-workshop`) bietet Build und
Vorschau direkt im Editor. Sie ruft `pdflatex` im Hintergrund auf; die
Konfiguration oben funktioniert damit ohne Änderungen.

## Hinweis

Die Folien referenzieren die ausformulierten Szenarien in
[../docs/08_nutzungsszenarien.md](../docs/08_nutzungsszenarien.md). So sind die
User Stories auch außerhalb der Präsentation dokumentiert.
