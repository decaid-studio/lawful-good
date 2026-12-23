<p align="center"><img src="assets/readme-header@2x.png" width="100%" alt="lawful-good: open, machine-readable AI governance by DECAID (KI-generiertes Bild)"></p>

# lawful-good

**Open, machine-readable AI governance for AI systems and agents.**
By [DECAID](https://www.decaid.ai) · Code MIT · Content CC BY 4.0

> Status: v0.1 · Not legal advice · Not a basis for EU AI Act conformity. See [NOTICE.md](NOTICE.md).

[Deutsch ↓](#deutsch)

## Why

**Governance with AI, not only governance for AI.** More and more organisations use AI
agents to take in, research and pre-assess new AI use cases. Those agents need a rulebook
they can read. `lawful-good` is that open rulebook: triage, policy, controls, check items
and triggers as data, with people deciding at the gates.

Most AI systems are not high-risk under the EU AI Act. For them, the law asks for little
beyond supporting AI literacy and, for some systems, transparency. Yet companies still want
to run them safely: with clear ownership, least privilege, monitoring and a way to stop an
agent that goes wrong. There is no harmonised standard for this space. `lawful-good`
publishes DECAID's own governance recommendations for it.

**Governance, not compliance.** This repository helps you run AI systems well. It does not
show conformity with any law or standard.

## Where it fits

Requirements come from outside: laws, sector rules, standards. An AI policy turns them into
rules, and operations turn the rules into tasks. lawful-good refers to the requirements and
covers the policy, but its focus is operations: what to do with a tool, a use case or an
agent today. How requirements are derived is explained in DECAID's [first white paper](https://www.decaid.ai/downloads/ki-governance-whitepaper).
AI literacy carries everything; it is not part of this repository.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/einordnung-en-dark@2x.png">
  <img src="assets/einordnung-en-light@2x.png" width="100%" alt="Where lawful-good fits: external requirements (EU AI Act, GDPR, IT security law, copyright, works council law, standards) are turned into rules (AI policy, roles), which are turned into operational tasks: AI inventory and tool approval, EU AI Act triage, agent levels and controls, assessment gates G0 to G5, labelling. Triggers keep every case current; a person decides at every gate. Foundation: AI literacy and existing rules.">
</picture>

## What's inside

| Content | Question it answers | Format |
|---|---|---|
| **EU AI Act triage** | Does the AI Act apply, in which role, and does the case need legal review? Ends with a record for the AI register and a list of other law to check in parallel | Decision tree, YAML (DE/EN) |
| **AI tool approval and AI inventory** | Can we approve this AI tool, for which purpose and data, and under which conditions? The record is the entry in the AI inventory | Decision tree, YAML (DE/EN) |
| **Labelling** | Do we have to disclose that an image, video, audio or text is AI-generated, and how? Covers deepfakes, artistic works and texts on matters of public interest | Decision tree, YAML (DE/EN) |
| **AI policy template** | What do we commit to? Every rule links to the controls and check items | Markdown (German) |
| **Agentic Governance Framework** | How do agents enforce it? 8 clearance levels, 7 architectural controls, 6 supplementary practices | YAML (DE/EN) |
| **AI system assessment catalog** | Does it work? 36 check items in six gates with maturity criteria, evidence and reassessment triggers, plus a module for generated content | YAML (DE/EN) |
| **Agent skill** | How does an agent use all of this without loading it whole? Runs the triage step by step and returns levels, controls, check items and triggers on request | SKILL.md and Python script, for Claude and Langdock |

A use case runs through them in order. Outside the AI Act, the triage ends with a documented
result instead.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/schaubild-en-dark@2x.png">
  <img src="assets/schaubild-en-light@2x.png" width="100%" alt="How a use case runs through lawful-good: use case, triage (stop and legal review if possibly prohibited, high-risk or unclear), assessment gates G0 to G5, a person decides, triggers keep the case up to date. Foundation: policy, agentic framework, assessment catalog.">
</picture>

Scoring, weights and decision logic of the DECAID assessment are not part of this
repository. The background is explained in DECAID's white paper *Agentic Governance –
Wenn KI handelt statt antwortet*, available at [decaid.ai](https://www.decaid.ai/downloads/agentic-governance).

## Example

[A worked example](examples/kundenservice-agent.md) takes a fictional agent for customer
e-mails through all five steps: triage answers with justifications, clearance level and
controls, an excerpt of the assessment, the decision with conditions, and the triggers. A
variant shows the stop when the same agent would screen job applications. (German for now.)

[A second example](examples/toolfreigabe-schreibassistent.md) approves a fictional AI writing
assistant: from the tree's answers to conditions with owners and the entry in the AI inventory.
An empty inventory you can open in any spreadsheet: [`templates/ki-inventar-vorlage.csv`](templates/ki-inventar-vorlage.csv).

## Principle

**Automate up to the judgement call, then a human decides.**
The data structures questions, thresholds and triggers. Weighing risks in a specific case
stays with people. On critical triage questions, "unclear" always stops; the tooling
enforces this rule.

## Repository layout

```
catalog/decision-trees/   EU AI Act triage
catalog/frameworks/       Agentic Governance Framework
catalog/assessments/      AI system assessment catalog
crosswalks/               Links between catalogs
templates/                AI policy template (Markdown), AI inventory (CSV)
schema/                   JSON Schemas
skill/lawful-good/        Agent skill (SKILL.md and script) for Claude and Langdock
tools/lg.py               Validate, build and run the triage
examples/                 Worked example of a use case
assets/                   Banner and diagram (PNG), sources in assets/source/
CHANGELOG.md              Changes and how we keep the content current
AGENTS.md                 How agents should use this repository
```

## Quick start

```bash
pip install -r requirements.txt
python tools/lg.py triage --lang en   # walk through the triage in the terminal
python tools/lg.py triage --tree eu-ai-act-labelling --lang en   # labelling
python tools/lg.py triage --tree ai-tool-approval --lang en     # AI tool approval
python tools/lg.py validate           # schema and reference checks
python tools/lg.py build              # writes dist/lawful-good.json
```

Agents: read [AGENTS.md](AGENTS.md).

### As an agent skill

`python tools/lg.py build` also writes `dist/lawful-good-skill.zip`. Upload it as a skill in
Claude or import it into Langdock. The skill runs the triage step by step through a script, so a
question cannot be skipped and "unclear" stops; it also returns clearance levels, controls, check
items per gate and reassessment triggers on request. The script needs Python 3 and nothing else.

## Roadmap

- **More modules** for the assessment catalog, e.g. third-country transfers, copyright and
  licences, employees and co-determination, own development and training
- **Example governance agent**: takes in a use case from e-mail or a ticket, runs it through
  the triage and the catalog, hands decisions to people at the gates and watches the
  reassessment triggers, using tools organisations already have
- **Executable tests** per control: check that a boundary actually holds, not only that it
  is documented
- **English version** of the policy template
- **Mappings** to openly available frameworks such as the NIST AI RMF, and to AIUC-1 once
  its terms of use allow it
- **OSCAL export**
- **MCP server** on European infrastructure, so agents can query the rulebook directly

**Updates:** we review all content monthly and update it when the EU AI Act or official
guidance changes. Every change is listed in [CHANGELOG.md](CHANGELOG.md).

Ideas and pull requests are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

**High-risk AI?** This repository is not the right place. For the status of the harmonised
standards see [ai-act-standards.com](https://ai-act-standards.com/), and seek legal advice.

## Licenses

| What | License |
|---|---|
| Code and schemas (`tools/`, `schema/`, workflows) | [MIT](LICENSE) |
| Content (decision tree, frameworks, catalogs, crosswalks, template) | [CC BY 4.0](LICENSE-CONTENT) |

Rights holder: DECAID Group GmbH. Attribution: *"lawful-good by DECAID, CC BY 4.0"*.

---

## Deutsch

**Offene, maschinenlesbare KI-Governance für KI-Systeme und Agenten.**

**Governance mit KI, nicht nur Governance für KI.** Immer mehr Unternehmen lassen neue
KI-Anwendungsfälle von Agenten aufnehmen, recherchieren und vorbewerten. Diese Agenten
brauchen ein Regelwerk, das sie lesen können. `lawful-good` ist dieses offene Regelwerk:
Vorprüfung, Richtlinie, Controls, Prüfpunkte und Trigger als Daten, und an den Gates
entscheiden Menschen.

Die meisten KI-Systeme sind nach dem EU AI Act kein Hochrisiko. Für sie verlangt das Gesetz
wenig über die Förderung von KI-Kompetenz und, für manche Systeme, Transparenz hinaus.
Trotzdem wollen Unternehmen sie sicher betreiben: mit klarer Verantwortung, minimalen
Rechten, Monitoring und der Möglichkeit, einen fehlgeleiteten Agenten zu stoppen. Für diesen
Bereich gibt es keine harmonisierte Norm. `lawful-good` veröffentlicht dafür die
Governance-Empfehlungen von DECAID.

**Governance, nicht Compliance.** Das Repository hilft, KI-Systeme gut zu betreiben. Es weist
keine Konformität mit Gesetzen oder Normen nach.

Einordnung: Anforderungen kommen von außen, die Richtlinie macht daraus Regeln, der Betrieb
macht daraus Aufgaben. lawful-good verweist auf die Anforderungen und deckt die Richtlinie ab,
der Schwerpunkt liegt aber im Betrieb. Wie man Anforderungen herleitet, beschreibt das
[erste Whitepaper von DECAID](https://www.decaid.ai/downloads/ki-governance-whitepaper). Das Fundament ist KI-Kompetenz; sie ist nicht Teil des
Repositorys.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/einordnung-de-dark@2x.png">
  <img src="assets/einordnung-de-light@2x.png" width="100%" alt="Wo lawful-good ansetzt: Anforderungen von außen (EU AI Act, DSGVO, IT-Sicherheitsrecht, Urheberrecht, Betriebsverfassung, Normen) werden zu Regeln (KI-Richtlinie, Rollen) und daraus zu operativen Aufgaben: KI-Inventar und Toolfreigabe, Vorprüfung EU AI Act, Level und Kontrollen für Agenten, Prüfkatalog G0 bis G5, Kennzeichnung. Trigger halten jeden Fall aktuell, an jedem Gate entscheidet ein Mensch. Fundament: KI-Kompetenz und bestehende Regelwerke.">
</picture>

Inhalt:

- **Vorprüfung nach dem EU AI Act**: Entscheidungsbaum zu KI-System, räumlichem und
  sachlichem Anwendungsbereich, Rolle, Verboten, Hochrisiko und Transparenz. Bei
  Verbotsverdacht, möglichem Hochrisiko oder Unklarheit: Stopp und rechtliche Prüfung. Am
  Ende stehen ein Protokoll für das KI-Register und die Rechtsgebiete, die parallel zu
  prüfen sind
- **Toolfreigabe und KI-Inventar**: Entscheidungsbaum, ob ein KI-Tool für welchen Zweck, welche
  Daten und unter welchen Auflagen freigegeben werden kann. Das Protokoll ist der Eintrag im
  KI-Inventar
- **Kennzeichnung**: Entscheidungsbaum, ob und wie KI-erzeugte Bilder, Videos, Töne und
  Texte offenzulegen sind, mit Deepfakes, künstlerischen Werken und Texten von öffentlichem
  Interesse
- **Vorlage für eine KI-Richtlinie**, jede Regel verknüpft mit Controls und Prüfpunkten
- **Agentic Governance Framework**: 8 Level, 7 Kontrollen, 6 ergänzende Praktiken für Agenten
- **Prüfkatalog zur KI-Systemprüfung**: 36 Prüfpunkte in sechs Gates mit Reifegraden,
  Nachweisen und Reassessment-Triggern, dazu ein Modul für generierte Inhalte

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/schaubild-de-dark@2x.png">
  <img src="assets/schaubild-de-light@2x.png" width="100%" alt="So läuft ein Use Case durch lawful-good: Use Case, Vorprüfung (bei Verbotsverdacht, Hochrisiko oder Unklarheit Stopp und rechtliche Prüfung), Prüfkatalog mit Gates G0 bis G5, ein Mensch entscheidet, Trigger halten den Fall aktuell. Fundament: Richtlinie, Agentic Framework, Prüfkatalog.">
</picture>

Ausprobieren: `python tools/lg.py triage`, für die Kennzeichnung `--tree eu-ai-act-labelling`, für die Toolfreigabe `--tree ai-tool-approval`

Beispiel: Der [Beispielfall](examples/kundenservice-agent.md) führt einen fiktiven Agenten für
Kundenmails durch alle fünf Schritte, von der Vorprüfung bis zu den Triggern. Ein
[zweiter Beispielfall](examples/toolfreigabe-schreibassistent.md) gibt einen KI-Schreibassistenten
frei, bis zum Eintrag im KI-Inventar. Die leere [Inventar-Vorlage](templates/ki-inventar-vorlage.csv)
öffnet sich in Excel oder jeder Tabelle.

Aktualisierung: Wir prüfen alle Inhalte monatlich und passen sie an, wenn sich der AI Act oder
offizielle Leitlinien ändern. Jede Änderung steht im [CHANGELOG.md](CHANGELOG.md).

Als Skill für Agenten: `python tools/lg.py build` schreibt zusätzlich
`dist/lawful-good-skill.zip`. Das Archiv lässt sich als Skill in Claude hochladen oder in
Langdock importieren. Der Skill führt die Vorprüfung Frage für Frage über ein Skript, sodass
keine Frage übersprungen werden kann und „unklar“ stoppt. Auf Abruf liefert er außerdem Level,
Controls, Prüfpunkte je Gate und Reassessment-Trigger. Das Skript braucht nur Python 3.

Bewertungslogik, Gewichte und Scoring der DECAID-Prüfung sind nicht Teil des Repositorys.
Hintergrund im Whitepaper *Agentic Governance – Wenn KI handelt statt antwortet* auf
[decaid.ai](https://www.decaid.ai/downloads/agentic-governance).

Leitsatz: **Automatisieren bis zur Abwägung, dann entscheidet ein Mensch.**

**Hochrisiko-KI?** Dafür ist dieses Repository nicht gedacht. Zum Stand der harmonisierten
Normen siehe [ai-act-standards.com](https://ai-act-standards.com/); lassen Sie sich rechtlich
beraten.

Lizenzen: Code und Schemas MIT, Inhalte CC BY 4.0. Rechteinhaberin: DECAID Group GmbH.
