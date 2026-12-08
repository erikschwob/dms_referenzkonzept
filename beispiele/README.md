# Beispieldaten

Fiktive, illustrative Daten, auf denen die Skripte in [../scripts/](../scripts/)
laufen. Keine echten Personen, keine realen Vorgänge.

| Datei | Inhalt | genutzt von |
|---|---|---|
| [dokumente_metadaten.csv](dokumente_metadaten.csv) | 45 fiktive Dokumente mit Metadaten | dms_report.py, retention_job.py |
| [dateinamen_pruefung.txt](dateinamen_pruefung.txt) | gültige und ungültige Dateinamen | namens_check.py |
| [hr_api_export.json](hr_api_export.json) | Mock-Antwort einer HR-/Identity-API | erp_hr_sync_mock.py |
| [backups_manifest.csv](backups_manifest.csv) | fiktives Backup-Manifest | backup_check.py |

Die Daten sind bewusst so gewählt, dass die Skripte aussagekräftige Ergebnisse
zeigen: erreichte Aufbewahrungsfristen, Namensverstöße, ein ausgeschiedener
Nutzer, eine fehlgeschlagene Backup-Prüfsumme.
