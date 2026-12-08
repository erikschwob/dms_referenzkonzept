# 03 Berechtigungskonzept (RBAC)

Benutzer- und Rechteverwaltung ist eine Kernaufgabe in jedem DMS. Dieses Dokument
beschreibt ein rollenbasiertes Zugriffsmodell (RBAC) nach dem Grundsatz **Least
Privilege**: Jede Rolle erhält nur die Rechte, die ihre Aufgabe erfordert, und
sieht standardmäßig nur die eigene Einrichtung. Die maschinenlesbare Fassung ist
[governance/rollen.yaml](../governance/rollen.yaml); der Trockenlauf dazu ist
[rechte_provisionierung.py](../scripts/rechte_provisionierung.py).

## Prinzipien

1. **Least Privilege:** im Zweifel weniger Rechte.
2. **Föderierte Trennung nach Einrichtung:** Standard-Scope ist die eigene
   Einrichtung. Jede Fakultät und jede Verwaltungsabteilung hat eine eigene
   **Einrichtungsadministration** (lokale Rechtepflege) unter zentralen
   URZ-Standards. Nur wenige Rollen (Justiziariat, Revision, DMS-Administration)
   arbeiten übergreifend.
3. **Rollen statt Einzelrechte:** Rechte hängen an Rollen, nicht an Personen.
   Das macht Vergabe und Entzug reproduzierbar und auditierbar.
4. **Herkunft aus dem HR-System:** wer welche Rolle bekommt, folgt möglichst aus
   dem führenden Identitätssystem (siehe [05 Integrationen](05_integrationen.md)).
5. **Löschung ist Sonderfall:** kein operatives Recht enthält „löschen". Das
   läuft ausschließlich über den kontrollierten Retention-Prozess.
6. **Schutzbedarf steuert Zusatzmaßnahmen:** Dokumenttypen mit hohem Schutzbedarf
   (Personal-, Berufungsakten) erhalten engere Zugriffskreise und Protokollierung
   (siehe Abschnitt „Schutzbedarf" und [07 Datenschutz](07_datenschutz_grundschutz.md)).

## Rechte-Vokabular

| Recht | Bedeutung |
|---|---|
| lesen | Dokumente ansehen und suchen |
| hochladen | neue Dokumente einstellen |
| metadaten_bearbeiten | Metadaten ändern |
| workflow_freigeben | Aufgaben freigeben/weiterleiten |
| exportieren | Dokumente/Metadaten exportieren |
| rollen_verwalten | Nutzer und Rollen administrieren |
| loeschen | Dokumente löschen. **Bewusst an keine Rolle vergeben:** Löschung läuft ausschließlich über den kontrollierten Retention-Prozess (Vier-Augen-Prinzip, siehe Prinzip 5) |

## Rollen-Rechte-Matrix

| Rolle | Scope | lesen | hochladen | metadaten | workflow | export | rollen |
|---|---|:--:|:--:|:--:|:--:|:--:|:--:|
| dms_administrator | alle | x | x | x | x | x | x |
| einrichtungsadministration | eigene | x | x | x | x | x | |
| sachbearbeitung | eigene | x | x | x | x | | |
| studierendensekretariat | eigene | x | x | x | | | |
| justiziariat | alle | x | x | x | | x | |
| revision_lesend | alle | x | | | | x | |
| archivverwaltung | eigene | x | x | x | | x | |
| mitarbeitende_standard | eigene | x | x | | | | |

*Hinweis: Keine der operativen Rollen hat das Recht „löschen". Die
DMS-Administration hat „rollen_verwalten", aber im Normalbetrieb keinen
fachlichen Eingriff in Inhalte; sie betreibt das System.*

## Warum diese Rollen

- **Sachbearbeitung** ist die häufigste Rolle: erfassen, ergänzen, im Workflow
  weitergeben, aber nichts endgültig entscheiden.
- **Einrichtungsadministration** ordnet die eigene Einrichtung (Fakultät oder
  Verwaltungsabteilung) und gibt frei. Sie ist der lokale Teil des föderierten
  Modells: dezentral pflegen, zentral standardisiert.
- **Studierendensekretariat** (Abteilung 1) braucht Zugriff auf sensible Studien-
  und Prüfungsunterlagen, aber keine Workflow-Freigabe über Einrichtungen hinweg.
- **Justiziariat** braucht übergreifenden Zugriff auf Verträge und
  Berufungsakten für die rechtliche Prüfung.
- **Revision (nur lesend)** verkörpert die Kontrollfunktion: alles sehen, nichts
  verändern.
- **Archivverwaltung** (Universitätsarchiv) übernimmt archivwürdige Unterlagen
  am Ende des Lebenszyklus und verwahrt sie dauerhaft.
- **DMS-Administration** betreibt, provisioniert und automatisiert, greift aber
  nicht in fachliche Inhalte ein.

## Schutzbedarf (in Anlehnung an BSI-Grundschutz)

Nicht jedes Dokument ist gleich schützenswert. Der Schutzbedarf leitet sich aus
dem Dokumenttyp ab und bestimmt, wie eng der Zugriffskreis und wie streng die
Protokollierung ist.

| Schutzbedarf | Dokumenttypen (Beispiele) | Konsequenz im DMS |
|---|---|---|
| sehr_hoch | personaldokument, berufungsakte | engster Kreis (nur zuständige Einrichtung + Justiziariat), lückenlose Zugriffsprotokollierung, Verschlüsselung; **Personalrat-Beteiligung** bei Beschäftigtendaten |
| hoch | pruefungsakte, immatrikulationsunterlage, vertrag | Zugriff auf die Sachbearbeitung der eigenen Einrichtung beschränkt, Protokollierung |
| normal | rechnung, bestellung, sitzungsprotokoll, dienstreiseantrag, drittmittelbescheid | Standard-Rechtetrennung nach Einrichtung |

Das Feld `schutzbedarf` ist im
[Metadatenschema](../governance/metadaten_schema.yaml) als optionales, aus dem
Dokumenttyp ableitbares Feld vorgesehen. Details in
[07 Datenschutz und Grundschutz](07_datenschutz_grundschutz.md).

## Beispiel: sichtbarer Ausschnitt

```mermaid
flowchart TB
    subgraph FNW-Sicht
        A[a.schulz Einrichtungsadmin FNW] --> D1[Dokumente FNW]
    end
    subgraph Uebergreifend
        R[t.becker Revision lesend] --> D1
        R --> D2[Dokumente ABT2]
        R --> D3[Dokumente FRW]
        J[r.wagner Justiziariat] --> V[Vertraege & Berufungsakten aller Einrichtungen]
    end
```

*Abbildung: Der Fakultätsadmin sieht nur seine Einrichtung, Revision und
Justiziariat arbeiten übergreifend im Rahmen ihrer Aufgabe.*

## Vom Modell zur Umsetzung

Der Trockenlauf [rechte_provisionierung.py](../scripts/rechte_provisionierung.py)
liest [rollen.yaml](../governance/rollen.yaml) und zeigt pro Nutzer, welche
Rechte gesetzt würden. So ist die Rechtevergabe reproduzierbar und vor der
Ausführung prüfbar. Im Echtbetrieb würde der Apply-Schritt die Rechte über die
DMS-/Identity-API setzen; diese Stelle ist im Skript bewusst als Platzhalter
markiert.
