# 02 Governance: Namen, Metadaten, Lebenszyklus

Governance ist der Teil, der ein DMS von einem Dateiablage-Chaos unterscheidet.
Dieses Dokument legt fest, wie Dokumente benannt, beschrieben und über ihren
Lebensweg gesteuert werden. Es ist die gemeinsame Grundlage für Menschen (die
Konvention verstehen) und Maschinen (die sie prüfen, siehe
[namens_check.py](../scripts/namens_check.py)).

## Namens- und Ablagekonvention

**Schema:** `YYYY-MM-DD_typ_thema_vX`

| Teil | Regel | Beispiel |
|---|---|---|
| `YYYY-MM-DD` | Dokumentdatum, ISO 8601, mit führenden Nullen | `2024-07-30` |
| `typ` | Dokumenttyp aus der Whitelist, klein | `rechnung` |
| `thema` | knappes Thema, klein, Wörter mit `_` getrennt, keine Leerzeichen/Umlaute | `bueromaterial` |
| `vX` | Version, beginnend bei `v1` | `v1` |

**Vollständiges Beispiel:** `2024-07-30_rechnung_bueromaterial_v1.pdf`

Warum so: Ein datumsführender Name sortiert chronologisch, der Typ macht den
Inhalt sofort erkennbar und steuert die Aufbewahrung, die Version verhindert
stille Überschreibungen. Die Regel ist mit einem einfachen, erklärbaren Regex
prüfbar. Der Spickzettel für Nutzer liegt in
[schulung/namenskonventionen_spickzettel_DE.md](../schulung/namenskonventionen_spickzettel_DE.md).

> **Hinweis zum Verhältnis Name vs. Metadaten:** Im DMS ist der Dateiname
> nachrangig, weil die Metadaten führen. Die Konvention bleibt trotzdem wertvoll:
> beim Import, beim Export, in Mail-Anhängen und überall dort, wo Dateien das DMS
> verlassen.

## Metadatenschema

Jedes Dokument trägt einen festen Satz an Metadaten. Die maschinenlesbare
Fassung mit erlaubten Werten ist
[governance/metadaten_schema.yaml](../governance/metadaten_schema.yaml).

| Feld | Pflicht | Zweck |
|---|---|---|
| dokument_id | ja | technische Eindeutigkeit |
| dokumenttyp | ja | Klasse, steuert Aufbewahrung und Workflow |
| einrichtung | ja | Grundlage der Rechtetrennung |
| korrespondent | ja | Absender/Herausgeber |
| kostenstelle | nein | buchhalterische Zuordnung |
| erstellt_am | ja | Dokumentdatum, Fristberechnung |
| aufbewahrung_jahre | ja | Aufbewahrungsfrist (99 = dauerhaft) |
| status | ja | Position im Lebenszyklus |
| vertraulichkeit | ja | Schutzbedarf, Sichtbarkeit |
| tags | nein | freie Feinsuche |

## Lebenszyklus eines Dokuments

```mermaid
stateDiagram-v2
    [*] --> eingegangen
    eingegangen --> geprueft: Metadaten & Sachprüfung
    geprueft --> abgelegt: Freigabe
    abgelegt --> zur_archivierung: Aufbewahrungsfrist erreicht
    zur_archivierung --> archiviert: Bestätigung Justiziariat
    archiviert --> [*]: Übergabe Archiv oder Löschung
```

*Abbildung: Statusmodell. Ein Dokument bewegt sich nur vorwärts und nur über
definierte Übergänge. Der Übergang zur Löschung/Archivierung erfordert eine
fachliche Bestätigung (Vier-Augen-Prinzip), siehe
[06 Aufbewahrung im Workflow](../governance/workflows.yaml).*

## Aufbewahrungsfristen

Die Fristen je Dokumenttyp stehen im
[Annahmen-Katalog](00_annahmen.md#dokumenttypen-und-aufbewahrung) und im
Metadatenschema. Sie sind Annahmen, an handels-, steuer- und hochschulrechtliche
Vorgaben angelehnt, und im Echtbetrieb mit dem Justiziariat verbindlich zu
klären. Die technische Überwachung übernimmt
[retention_job.py](../scripts/retention_job.py), die rechtliche Entscheidung
bleibt beim Menschen.

## Rollen der Governance-Dateien

| Datei | Inhalt |
|---|---|
| [governance/metadaten_schema.yaml](../governance/metadaten_schema.yaml) | Felder, Pflichtangaben, erlaubte Werte |
| [governance/rollen.yaml](../governance/rollen.yaml) | RBAC-Rollen und Rechte |
| [governance/workflows.yaml](../governance/workflows.yaml) | Ablaufdefinitionen mit SLA |

Diese Dateien sind versioniert. Änderungen sind damit nachvollziehbar und
überprüfbar, was für ein revisionssicheres DMS wichtig ist.
