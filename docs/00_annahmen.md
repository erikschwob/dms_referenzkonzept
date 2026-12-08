# 00 Annahmen-Katalog

Dieses Dokument macht das fiktive Szenario konkret. Alle weiteren Artefakte
(Architektur, Governance, Prozesse, Skripte) bauen auf diesen Annahmen auf. Es
ist bewusst ein Modell, kein Nachbau eines realen Systems. Wo eine Annahme
getroffen wurde, ist sie als solche gekennzeichnet.

> **Warum ein Annahmen-Katalog?** Wenn die Rahmenbedingungen offen dastehen, lassen
> sich Entscheidungen nachvollziehen und später korrigieren.

## Die fiktive Einrichtung

**Universität Musterstadt (UMS)**, englisch *Musterstadt University*. Eine
mittelgroße Volluniversität. Alle Namen, Zahlen und Personen sind erfunden.

| Kennzahl | Annahme | Begründung / Quelle der Annahme |
|---|---|---|
| Beschäftigte | 1.240 | Größenordnung einer mittleren Uni; steuert Nutzer-/Rechteverwaltung |
| Studierende | 13.800 | treibt das Volumen an Immatrikulations- und Prüfungsunterlagen |
| Dokumentzugänge / Jahr | ca. 85.000 | Basis für Kapazitäts- und Archivplanung |
| Aktiver Bestand | ca. 620.000 | Größenordnung für Such-/Backup-Konzept |
| Betreiber | Universitätsrechenzentrum (URZ) | betreibt das DMS technisch |

## Organisationsstruktur (Einrichtungen)

Eine Universität ist **föderal** aufgebaut: eigenständige Fakultäten neben einer
zentralen Verwaltung. Das Modell bildet einen **repräsentativen Ausschnitt** ab
(drei Fakultäten statt real rund neun), damit das Rollen- und Ablagemodell
überschaubar bleibt; die Verwaltung ist dafür realistisch in **Abteilungen**
gegliedert. Genau diese Struktur bestimmt die Rechtetrennung im DMS.

| Kürzel | Einrichtung | Rolle im Szenario |
|---|---|---|
| FNW | Fakultät für Naturwissenschaften | Drittmittel, Labor, Berufungen |
| FRW | Fakultät für Rechts- und Wirtschaftswissenschaften | Verträge, Berufungen |
| FGS | Fakultät für Geistes- und Sozialwissenschaften | Drittmittel, Lehre |
| ABT1 | Abteilung 1 – Studium und Lehre | Immatrikulation, Prüfungsunterlagen |
| ABT2 | Abteilung 2 – Finanzen | Rechnungen, Buchungsbelege, Beschaffung |
| ABT3 | Abteilung 3 – Personal | Personalakten, Arbeitsverträge (hochsensibel) |
| ABT4 | Abteilung 4 – Bau, Liegenschaften, Gebäudemanagement | Bau-/Wartungsverträge, Pläne |
| ABT6 | Abteilung 6 – Forschung, Transfer, Drittmittel | Drittmittelservice, Kooperationsverträge |
| REKT | Rektorat, zentrale Gremien und Stabsstellen | Senat, Justiziariat, Datenschutz, Innenrevision |
| UB | Universitätsbibliothek | Beschaffung, Lizenzen |
| URZ | Universitätsrechenzentrum | Betrieb des DMS |
| UARCHIV | Universitätsarchiv | Übernahme und dauerhafte Verwahrung archivwürdiger Unterlagen |

*Die Verwaltung folgt einem üblichen Abteilungsschnitt (1 Studium/Lehre,
2 Finanzen, 3 Personal, 4 Bau, 6 Forschung/Drittmittel). Eine Abteilung 5 gibt es
im Modell nicht.*

```mermaid
flowchart TD
    UMS[Universitaet Musterstadt]
    UMS --> FAK[Fakultaeten: FNW, FRW, FGS]
    UMS --> ZV[Zentrale Verwaltung]
    ZV --> A1[ABT1 Studium und Lehre]
    ZV --> A2[ABT2 Finanzen]
    ZV --> A3[ABT3 Personal]
    ZV --> A4[ABT4 Bau]
    ZV --> A6[ABT6 Forschung/Drittmittel]
    UMS --> REKT[REKT Rektorat/Gremien/Stabsstellen]
    UMS --> UB[UB Bibliothek]
    UMS --> URZ[URZ betreibt DMS]
    UMS --> UARCHIV[UARCHIV Universitaetsarchiv]
```

*Abbildung: Organisatorische Einbettung (repräsentativer Ausschnitt). Die
Rechtetrennung folgt genau dieser Struktur; einrichtungslokale Administration
unter zentralen URZ-Standards (siehe [03 Berechtigungskonzept](03_berechtigungskonzept.md)).*

## Dokumenttypen und Aufbewahrung

Zehn Dokumenttypen decken den Großteil des dokumentenbezogenen Geschäfts ab. Die
Aufbewahrungsfristen sind Annahmen, an handels-, steuer-, hochschul- und
landesrechtliche Vorgaben angelehnt und im Echtbetrieb mit dem Justiziariat zu
bestätigen. Der Wert **99 = dauerhaft** kennzeichnet archivwürdige Unterlagen.

| Dokumenttyp | Aufbewahrung (Jahre) | Grundlage der Annahme |
|---|---|---|
| rechnung | 10 | § 147 AO, § 257 HGB (Buchungsbelege) |
| vertrag | 10 | ab Vertragsende, handels-/steuerrechtlich |
| bestellung | 6 | Handelsbrief, § 257 HGB |
| pruefungsakte | 50 | dauerhafte Nachweisbarkeit von Abschlüssen (Annahme) |
| immatrikulationsunterlage | 5 | nach Exmatrikulation (Annahme, landesrechtlich) |
| berufungsakte | 30 | Nachweis ordnungsgemäßer Verfahren (Annahme) |
| sitzungsprotokoll | 99 (dauerhaft) | Gremienüberlieferung, archivwürdig |
| dienstreiseantrag | 6 | Reisekostenabrechnung, steuerlich relevant |
| personaldokument | 30 | personalrechtliche Fristen (Annahme) |
| drittmittelbescheid | 10 | Verwendungsnachweis gegenüber Geldgebern |

Die maschinenlesbare Fassung liegt in
[governance/metadaten_schema.yaml](../governance/metadaten_schema.yaml) und
[docs/02_governance.md](02_governance.md).

## Stakeholder

| Stakeholder | Interesse am DMS |
|---|---|
| Sachbearbeitung | schnelles Erfassen und Wiederfinden |
| Einrichtungsadministration | Ordnung und Rechte in der eigenen Einrichtung (Fakultät oder Abteilung) |
| Justiziariat | Rechtssicherheit, Fristen, Nachweisbarkeit |
| Innenrevision | lückenloser, lesender Prüfzugriff |
| Abteilung 3 – Personal | Schutz vertraulicher Personaldaten |
| **Personalrat** | Mitbestimmung bei Verarbeitung von Beschäftigtendaten (Personalakten, Zugriffskontrolle) |
| Datenschutzbeauftragte:r | Löschfristen, Speicherbegrenzung, Protokollierung |
| Universitätsarchiv | Übernahme und dauerhafte Verwahrung archivwürdiger Unterlagen |
| Leitung / IT-Leitung | Betriebssicherheit, Kennzahlen, Transformation |
| DMS-Administration (URZ) | Betrieb, Automatisierung, Nutzerbefähigung |

## Technische Rahmenannahmen

- **Engine-Referenz:** Paperless-ngx als Open-Source-DMS (mein real betriebenes
  System). Es liefert OCR, Volltextsuche, Korrespondenten/Dokumenttypen/Tags,
  E-Mail-Ingest und eine REST-API. Details in
  [01 Architektur](01_architektur.md).
- **Betrieb:** on-premise im Universitätsrechenzentrum (URZ), keine Cloud.
- **Führendes Identitätssystem:** ein HR-/Identity-System liefert Nutzer und
  Kostenstellen (siehe [05 Integrationen](05_integrationen.md)).

## Bewusste Abgrenzungen (Scope)

- Kein produktiv laufendes DMS wird hier deployt. Die Skripte sind illustrativ
  und laufen auf den mitgelieferten Beispieldaten in
  [beispiele/](../beispiele/).
- Enterprise-Themen (Kubernetes, Cloud, Java/Spring) sind **nicht** Teil des
  Konzepts.
- SOAP wird nur konzeptionell behandelt, nicht implementiert.

*Stand: 2026-07-01. Änderungen an diesen Annahmen wirken auf alle darauf
aufbauenden Artefakte; größere Änderungen werden als ADR dokumentiert (siehe
[docs/adr/](adr/)).*
