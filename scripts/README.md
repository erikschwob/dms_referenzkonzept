# Skripte

Sechs kleine, kommentierte Python-Skripte, die zentrale DMS-Aufgaben
illustrieren. Sie laufen auf den Beispieldaten in [../beispiele/](../beispiele/),
sprechen keine echten Systeme an und sind als Trockenläufe angelegt.

## Voraussetzungen

- Python 3.10 oder neuer.
- Für zwei Skripte zusätzliche Pakete (siehe [requirements.txt](requirements.txt)):
  - `dms_report.py` benötigt **pandas**,
  - `rechte_provisionierung.py` und `erp_hr_sync_mock.py` benötigen **pyyaml**.
- Die übrigen Skripte laufen mit der Standardbibliothek.

Installation (optional, in einer virtuellen Umgebung empfohlen):

```
python -m venv .venv
.venv/Scripts/activate      # Windows
# source .venv/bin/activate # Linux/macOS
pip install -r scripts/requirements.txt
```

## Überblick

| Skript | Zweck | Abhängigkeit | Beispielaufruf |
|---|---|---|---|
| [namens_check.py](namens_check.py) | Dateinamen gegen Konvention prüfen | keine | `python scripts/namens_check.py` |
| [dms_report.py](dms_report.py) | Kennzahlen aus Metadaten | pandas | `python scripts/dms_report.py` |
| [rechte_provisionierung.py](rechte_provisionierung.py) | RBAC-Rechte aus rollen.yaml (Trockenlauf) | pyyaml | `python scripts/rechte_provisionierung.py` |
| [retention_job.py](retention_job.py) | fällige Aufbewahrungsfristen ermitteln | keine | `python scripts/retention_job.py --nur-faellig` |
| [erp_hr_sync_mock.py](erp_hr_sync_mock.py) | HR-Sync-Abgleich (Mock) | pyyaml | `python scripts/erp_hr_sync_mock.py` |
| [backup_check.py](backup_check.py) | Backup-Alter/Integrität prüfen | keine | `python scripts/backup_check.py` |

Jedes Skript unterstützt `--help`.

## Gemeinsame Prinzipien

- **Docstring** mit Zweck, Begründung und Grenzen am Dateikopf.
- **Kein Zugriff** auf echte Systeme: Netzaufrufe und Schreibzugriffe sind durch
  Mocks/Trockenläufe ersetzt; die Stellen sind als `TODO(Echtbetrieb)` markiert.
- **Sinnvolle Exit-Codes:** Prüfskripte geben bei Verstößen/Alarmen Code 1 zurück,
  damit sie sich in eine Pipeline einbinden lassen.
- **Erklärbarkeit vor Cleverness:** lieber lesbar als kurz.

## Hinweis zu Exit-Codes

`namens_check.py` und `backup_check.py` beenden sich mit Code 1, wenn sie
Verstöße bzw. Alarme finden. Das ist beabsichtigt (Nutzung als Prüf-Gate) und
kein Fehler des Skripts.
