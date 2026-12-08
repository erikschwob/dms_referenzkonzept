# 08 Nutzungsszenarien (User Stories)

Drei konkrete Durchläufe zeigen, wie das Konzept im Alltag wirkt. Jedes Szenario
nennt: Wer handelt, was die Person tut, was das System automatisch übernimmt und
wo der Beleg im Repo liegt. Dieselben Szenarien tragen die Projektpräsentation in
[praesentation/](../praesentation/).

## Szenario 1: Eine Eingangsrechnung wird abgelegt

**Wer:** Frau Müller, Sachbearbeitung in der Zentralen Universitätsverwaltung.

**Ablauf:**

1. Ein Lieferant schickt die Rechnung als PDF an das Funktionspostfach.
2. Frau Müller öffnet ihre Aufgabenliste im DMS. Die Rechnung ist bereits da.
3. Sie ergänzt Korrespondent, Kostenstelle und Betrag und gibt die Rechnung in
   die sachliche Prüfung.
4. Die Einrichtungsadministration gibt frei, die Rechnung wird revisionssicher
   abgelegt.

**Was das System automatisch tut:**

- E-Mail-Anhang einlesen (Ingest), OCR, Vorklassifikation als `rechnung`.
- Namensprüfung gegen die Konvention.
- Aufgabensteuerung mit SLA und Eskalation.
- Aufbewahrung auf 10 Jahre setzen, Volltext indexieren.

**Beleg im Repo:** [docs/04_prozesse/rechnungseingang.md](04_prozesse/rechnungseingang.md),
[governance/workflows.yaml](../governance/workflows.yaml),
[scripts/namens_check.py](../scripts/namens_check.py).

## Szenario 2: Eine neue Mitarbeiterin bekommt Rechte

**Wer:** Frau Neumann beginnt in der Fakultät für Rechts- und
Wirtschaftswissenschaften. Herr Klein (DMS-Administration) betreut die
Provisionierung.

**Ablauf:**

1. Das HR-System meldet die neue Mitarbeiterin mit Einrichtung und Soll-Rolle.
2. Der Abgleich zeigt: im DMS noch nicht vorhanden, also anlegen.
3. Herr Klein prüft den Trockenlauf und bestätigt.
4. Frau Neumann erhält genau die Rechte ihrer Rolle, begrenzt auf ihre
   Einrichtung (Least Privilege).

**Was das System automatisch tut:**

- HR-Daten über die Schnittstelle abgleichen (Mock: REST/JSON).
- Aktionsliste erzeugen: anlegen, aktualisieren, deaktivieren.
- Rechte reproduzierbar aus dem versionierten Rollenmodell ableiten.

**Beleg im Repo:** [docs/03_berechtigungskonzept.md](03_berechtigungskonzept.md),
[governance/rollen.yaml](../governance/rollen.yaml),
[scripts/erp_hr_sync_mock.py](../scripts/erp_hr_sync_mock.py),
[scripts/rechte_provisionierung.py](../scripts/rechte_provisionierung.py).

## Szenario 3: Eine Aufbewahrungsfrist läuft ab

**Wer:** Der Retention-Job (automatisch), Herr Klein (DMS-Administration) und das
Justiziariat.

**Ablauf:**

1. Der Job prüft monatlich, welche Dokumente ihre Frist erreicht haben.
2. Er erzeugt eine Vorschlagsliste, löscht aber nichts.
3. Das Justiziariat prüft die Liste rechtlich (Vier-Augen-Prinzip).
4. Bestätigte Dokumente werden archiviert oder gelöscht, der Vorgang wird
   protokolliert. Konflikte (z. B. steuerliche Aufbewahrung) bleiben offen und
   gehen zurück an die Rechtsprüfung.

**Was das System automatisch tut:**

- Fristen rechnen (`erstellt_am` + `aufbewahrung_jahre`), dauerhaft (99)
  ausnehmen.
- Vorschlagsliste erzeugen und in den Bestätigungs-Workflow geben.

**Beleg im Repo:** [scripts/retention_job.py](../scripts/retention_job.py),
[docs/07_datenschutz_grundschutz.md](07_datenschutz_grundschutz.md),
[governance/workflows.yaml](../governance/workflows.yaml).

## Gemeinsamer Nenner

Alle drei Szenarien nutzen dieselbe Governance, dieselben Rechte und dieselbe
Aufbewahrungssteuerung. Der Mensch entscheidet, das System bereitet vor,
erinnert und dokumentiert. Genau das ist die Rolle, die ein DMS gut ausfüllen
kann: entlasten, ohne zu entmündigen.
