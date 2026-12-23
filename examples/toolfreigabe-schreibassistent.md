# Beispielfall: Freigabe eines KI-Schreibassistenten

> **Fiktives Beispiel.** Unternehmen, Tool und Ergebnisse sind erfunden. Der Fall zeigt, wie
> eine Toolfreigabe durch lawful-good läuft. Er ist keine Rechtsberatung und bewertet kein
> echtes Produkt. *English: a fictional worked example of an AI tool approval. German only for
> now.*

Alle Fragen und Hinweise stammen unverändert aus dem Entscheidungsbaum
[`ai-tool-approval`](../catalog/decision-trees/ai-tool-approval.yaml); die Antworten sind die
des fiktiven Unternehmens.

## Der Fall

Das Marketing der **Radwerk Muster GmbH** (siehe auch der [Kundenservice-Agent](kundenservice-agent.md))
möchte einen KI-Schreibassistenten nutzen. Bisher arbeiten einige im Team mit privaten Konten
verschiedener Tools. Das soll aufhören: ein Tool, ein Tarif, klare Regeln.

| | |
|---|---|
| **Tool** | „Schreibassistent“ eines fiktiven Anbieters, Business-Tarif |
| **Zweck** | Entwürfe für Website, Newsletter und Social Media |
| **Nutzer** | 8 Beschäftigte im Marketing |
| **Daten** | Produktinfos, Kampagnenpläne, Preise vor Veröffentlichung |

## Durch den Baum

`python tools/lg.py triage --tree ai-tool-approval` oder im Skill `tool-approval`:

| Frage | Antwort | Nachweis |
|---|---|---|
| Ist festgelegt, wofür und von wem? | Ja | Zweck und Nutzergruppe siehe oben, im Antrag festgehalten. |
| Wofür werden die Ergebnisse verwendet? | Nach außen | Texte werden veröffentlicht. Ein Mensch prüft jeden Text vorher. |
| Welche Daten höchstens? | Intern, ohne Personenbezug | Kampagnenpläne und Preise vor Veröffentlichung. Kundendaten bleiben draußen. |
| Vertragliche Grundlage? | Ja | Business-Tarif mit Unternehmensvertrag. |
| Kein Training auf Eingaben? | Ja | Im Vertrag ausgeschlossen, im Admin-Bereich bestätigt. |
| Wo werden Daten verarbeitet? | EU | Laut Vertrag und Liste der Unterauftragsverarbeiter. |
| Zentrale Verwaltung? | Teilweise | Single Sign-on und Rollen ja, Protokolle nur 30 Tage. |
| Kann das Tool selbst handeln? | Nein | Keine Integrationen aktiviert. |
| Erzeugt es Inhalte für Veröffentlichungen? | Ja | Genau dafür ist es da. |
| Erfasst es Verhalten einzelner Beschäftigter? | Ja | Verläufe und Nutzungsstatistik je Person im Admin-Bereich. |
| Hinweise erfüllt oder als Auflagen festgehalten? | Als Auflagen | Siehe unten. |

**Ergebnis: Freigegeben unter Auflagen.**

## Die Hinweise werden zu Auflagen

| Hinweis aus dem Baum | Auflage | Owner | Frist |
|---|---|---|---|
| Nutzer vor dem Start befähigen (Art. 4) | 60 Minuten Einführung: was rein darf, was nicht | Leitung Marketing | vor Start |
| Ergebnisse wirken nach außen | Kein Text geht ohne Freigabe durch einen Menschen raus | Leitung Marketing | ab Start |
| Zentrale Verwaltung lückenhaft | Protokolle monatlich exportieren, Stichprobe von 3 Verläufen | IT | monatlich |
| Erzeugt Inhalte für Veröffentlichungen | Vor Veröffentlichung den [Kennzeichnungs-Baum](../catalog/decision-trees/eu-ai-act-labelling.yaml) anwenden | Leitung Marketing | ab Start |
| Erfasst Verhalten von Beschäftigten | Team informieren, Nutzungsstatistik je Person abschalten, Betriebsrat einbeziehen | Geschäftsführung | vor Start |

Was der Baum nicht verlangt, aber dazugehört: Die privaten Konten werden zum Start gekündigt.
Sonst gibt es zwei Tools, eins davon ohne Regeln.

## Eintrag im KI-Inventar

Die Spalten kommen aus dem `record` des Baums. Eine leere Vorlage liegt unter
[`templates/ki-inventar-vorlage.csv`](../templates/ki-inventar-vorlage.csv) und öffnet sich in
Excel oder jeder Tabelle.

| Feld | Eintrag |
|---|---|
| Tool, Anbieter, Tarif und Version | Schreibassistent (fiktiv), Business-Tarif |
| Zweck und Nutzergruppen | Entwürfe für Website, Newsletter und Social Media; 8 Beschäftigte im Marketing |
| Aktive Integrationen | keine |
| Höchste freigegebene Datenklasse | Interne Informationen, ohne Personenbezug |
| Version dieses Entscheidungsbaums | decaid.ai-tool-approval 0.1.0 |
| Jede Frage mit Antwort und Nachweis | siehe Tabelle oben |
| Ergebnis | Freigegeben unter Auflagen |
| Auflagen und Hinweise | 5 Auflagen, siehe oben |
| Owner des Tools | Leitung Marketing |
| Wer hat freigegeben | KI-Governance-Verantwortung *(ein Mensch, nicht der Agent)* |
| Datum | 11.01.2027 |
| Nächste Prüfung | 11.07.2027, früher bei neuem Zweck, neuer Integration, Tarif-, Anbieter- oder Modellwechsel |

## Variante: Jemand will Kundendaten hineinkopieren

Drei Monate später fragt der Vertrieb, ob er Angebote mit Kundendaten im selben Tool schreiben
darf. Das ist ein neuer Zweck und eine höhere Datenklasse, also eine neue Prüfung. Bei
„Vertrauliche oder personenbezogene Daten“ kommt der Hinweis zum Auftragsverarbeitungsvertrag
dazu, und die Freigabe für den Vertrieb ist ein eigener Inventareintrag. Die Freigabe für das
Marketing bleibt, wie sie ist.

## Variante: Bewerbungen vorsortieren

Die Personalabteilung möchte dasselbe Tool nutzen, um Bewerbungen zusammenzufassen und zu
sortieren. Bei „Wofür werden die Ergebnisse verwendet?“ lautet die Antwort „Bewertungen oder
Entscheidungen über Menschen“. Der Baum stoppt: erst die Vorprüfung nach EU AI Act. Die
ergibt Hochrisiko (Anhang III Nr. 4), und dafür reicht kein Entscheidungsbaum aus einem
Repository.
