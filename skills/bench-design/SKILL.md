---
name: bench-design
description: "How to design a bench: the click-through interview that turns a person's role, field and question into a configured council (bench.md plus a seats/ folder), either from a preset or from scratch. Covers the roster method (who decides whether the effort succeeds; what must be true), the scoring frame (drivers, weights, anchors, label), the assessment outline, and the default frames per kind of effort. Read by /council-setup and /council-bench, and by anyone editing a bench by hand."
---

# bench-design

A bench is one hat the principal wears: a role, a field, the kind of thing it assesses, the question it answers, and the seats that answer it. One person holds many benches (board member, founder, head of a function, parent). A bench is a folder:

```
benches/<slug>/
  bench.md          the hat, the question, the scoring frame, the roster index, the materials ladder
  seats/<id>.md     one seat brief per persona on the bench (the roster is this folder)
  context/          standing material every convening reads: the business or situation in brief,
                    glossary, strategy, org and people, prior decisions, house rules (see below)
  efforts/          one folder per thing the bench works on
```

Benches are cheap. Make one per hat, not one giant bench. Switching hats is switching the active bench.

## The interview (click-through screens, skip what is known)
Ask per `skills/asking`: screens of clickable choices, typing only where nothing can be offered, a confirmation card before anything is written. Say up front: "Five quick screens, mostly clicks." Skip any screen the conversation, `council.md` or the arguments already answer.

### Screen 1: the hat
| header | question | options (tailor from `council.md`'s "Hats not yet benched" and the conversation) |
| --- | --- | --- |
| Hat | Which hat is this bench for? | Up to four hats the principal already named, else: Board member or advisor · Founder or owner · Investor or deal team · Operator or functional leader |
| Assesses | What will this bench review? | New ventures or ideas · Deals (PE, M&A, investment) · Companies (diligence, board review) · Plans and initiatives (marketing, GTM, ops). Other covers decisions, research questions, personal choices |
| Org | Is this for an organization or personal? | The organization(s) named so far · Personal |

### Screen 2: the preset
Offer the presets whose noun and role match (`presets/*/bench.md` frontmatter), best match first and Recommended, with a one-line description of each and its seat count. Last option: **Build from scratch**. If more than four match, show the top three plus "See all presets".

### Screen 3: the field and the benchmark
| header | question | options |
| --- | --- | --- |
| Field | Which industry or field? | Two or three specific guesses from the conversation and the hat (sub-sector level) |
| Peers | Who should this bench usually be compared against? | Draft two or three reference classes from the answers so far ("PE-backed US healthcare services, $10–100M revenue") · "Decide per effort at intake". This becomes `reference_class_hint` |
| Geography | Which jurisdictions matter? | United States · North America · Europe · Global |
| Horizon | Over what period should it judge? | 6–12 months · 18–24 months · 3–5 years (preselect the preset's) |

### Screen 4: the question and the people
| header | question | options |
| --- | --- | --- |
| Question | What should the council answer each time? | The preset's `score_label`, adjusted to the field (Recommended) · one or two alternatives drafted from the hat |
| Decides | Whose reaction decides success? | multiSelect of the stakeholder seats the preset or the noun implies (customers, investors, regulators, partners, staff, a counterparty), best four first. Each becomes a stakeholder seat |
| Facts | What must be true? | multiSelect of the analyst seats the noun implies (financials, market, regulation, operations, valuation and precedent, technology, evidence), best four first. Each becomes an analyst seat |
| Briefing | Who gets a briefing after a round? | The preset's other party · Management team · Counterparty · Nobody |

If more seats are implied than fit, add one follow-up screen for the rest.

### Screen 5: materials and privacy
Before this screen, look for candidate context: folders in the workspace and connected drives (Google Drive, Notion, SharePoint) whose names match the organization or the hat.
| header | question | options |
| --- | --- | --- |
| Context | What should every review already know? | multiSelect of up to four found documents or folders (an overview, a strategy, an org chart, a glossary) · "Nothing yet, add later" |
| Materials | What does a serious review on this bench need? | Drafted ladders for the noun ("Board deck + financials + contracts", "Pitch + model + customer evidence") · "Use the preset's" (Recommended) |
| Privacy | How private are effort documents? | Committed to the private repo (Recommended) · Kept local, never committed |
| Gate | If key material is missing, should a run stop? | No, run lighter and say what's missing (Recommended) · Yes, stop until it arrives (`materials_gate: hard`) |

### Typing (only what cannot be clicked)
One short message, numbered one-line blanks, any may be left blank: the role title in this hat; what the principal can decide alone in this role and what they cannot; two example efforts. Offer drafted versions as clickable options first where the conversation allows.

### Confirm
Show the bench card: name, hat and role, noun, field, reference class, horizon, the question, the roster by layer, the other party, the materials ladder, privacy, and anything assumed. Then **Build this bench (Recommended)** / **Change something** / **Cancel**. Write nothing before Build.

## Roster method
- **Analysts** (phase 2) establish facts. Four to eight. Always include whichever of `financial`, `market-competitive`, `regulatory-policy`, `operating-model`, `research-evidence`, `options-tradeoffs`, `technical-feasibility`, `product-positioning`, `valuation-precedent` the "what must be true" answer implies.
- **Stakeholders** (phase 4) react from a seat. Four to twelve. One per constituency from "who decides". Map each to a library persona (`agents/`) and write a seat brief that names the sub-voice; if none fits, write a custom seat per `skills/seat-authoring`.
- **Red team** (phase 5): always `adversary` (the best-placed rival, opponent or skeptic), `pre-mortem`, and `evidence-auditor`. Never drop the auditor.
- The chair is always present and is not a seat file.
- Give each seat a default `relevance` (high / moderate / low). The chair re-rates per effort and drops Low stakeholders.

## Scoring frame
Four to eight drivers, weights summing to 100, each with anchors for 9–10, 5–6 and 0–2. Derive them from the question: what would have to be strong for the answer to be yes. Write anchors relative to peers in the reference class (5–6 is typical of those peers), and describe what is weak in the effort, not what is missing from the file: `skills/scoring` treats an unassessed driver as typical-with-a-wide-band, never as a low score. Name the `score_label` in words, and the `reference_class_hint` the base rate starts from. Add standards (thresholds) if the field needs them. Default frames by noun are below; adjust, do not copy blindly.

### Default frames
**company** (label: Probability of value creation over [horizon]): standing 20 · value_proposition 20 · operating 15 · runway 15 · regulatory 15 · capital 15.
**idea** (label: Probability this venture reaches [milestone] by [horizon]): problem_demand 20 · solution_differentiation 20 · market_timing 15 · economics 15 · team_execution 15 · capital_risk 15.
**deal** (label: Probability this deal returns [target] over [horizon]): asset_quality 20 · price_vs_value 20 · structure_terms 15 · execution_integration 15 · downside_protection 15 · alternatives 15.
**decision** (label: Likelihood this choice serves [goal] over [horizon]): fit_with_goals 20 · evidence_it_works 20 · cost_affordability 15 · reversibility_risk 15 · effect_on_people 15 · timing 15.
**initiative** (label: Likelihood this initiative delivers its objective by [date]): objective_value 20 · feasibility 20 · resourcing 15 · risk_compliance 15 · buy_in 15 · timing 15.
**question** (label: Confidence that the evidence supports the council's answer): evidence_quality 25 · consensus 20 · mechanism 20 · applicability 20 · counter_evidence 15.

## The context folder
`context/` is how the bench is "trained in" the business or the situation. Every convening reads it first, at every depth, and personas cite it as T1 ("context: strategy.md, section 2"). Keep it to what is stable across efforts; effort-specific material goes in the effort's `documents/`. Typical files: `overview.md`, `glossary.md`, `strategy.md`, `people.md`, `decisions.md`, `house-rules.md`. A `README.md` lists what is there and what is still wanted. A tighter harness (a company deployment) is a bench with a locked context folder, a locked source list and a depth cap in `## Depth profiles`.

## The materials ladder
Three lines in `bench.md` under `## Materials ladder`, one per depth, naming what the gate in `skills/intake` expects:
```
quick: nothing beyond the context folder
standard: <e.g. a management summary or plan, and the latest numbers>
deep: <e.g. the board deck, financial statements, contracts or the study base>
```
Add `materials_gate: hard` to the frontmatter when a convening must not proceed blind.

## Intake
Optional, recommended. An `## Intake` section in `bench.md` tunes the round-1 intake (`skills/intake`) for this hat, three lines:
```
track: deal | launch | decision | pricing | research
numbers: <the facts intake should always ask when the files lack them, e.g. value of a day of the principal's time; what a cost figure includes; list size>
checklist: <the documents the materials screen asks about, e.g. last 12 months of actuals; pricing history; client list>
```
`track` sets the default track (the goal on screen 1 can still change it). Without the section, intake uses the track defaults in `skills/intake` and this bench's materials ladder.

## Depth profiles
Defaults live in `skills/convening`. A bench that needs different cells writes only those under `## Depth profiles` as `profile.lever: value` lines (for example `standard.lookback_months: 120`, `deep.max_depth: standard`, `deep.chair_model: <id>`).

## Model plan (default)
Optional. A `## Model plan` section in `bench.md` holds the bench's default plan table in the `skills/run-planning` shape (no `ceiling`, no `approved:`). Run planning starts from it instead of the generic ladder, and a convening fired by the standing watch runs on it unattended. Write it once the bench has run a round or two and its measured costs are known.

## Assessment outline
Name the subject sections the assessment writes after the score (three to five), in order, and the stakeholder order. For a company: industry standing; competitive positioning and value proposition; operating strengths and weaknesses. For an idea: problem and demand; solution and differentiation; timing and economics. For a decision: the options; the evidence; the costs and reversibility; the people affected.

## bench.md
```
---
slug: <slug>
name: <display name of the hat>
principal_role: <role title>
organization: <org or personal>
field: <one line>
noun: company | idea | deal | decision | initiative | question | <own>
other_party: <who gets the briefing, or none>
horizon: <period>
reference_class_hint: <the default comparison group for the base rate: industry, sub-sector, stage or size, model, ownership; never 'all businesses'>
preset: <preset slug or custom>
rebuttal: on
lookback_months: 24
created: YYYY-MM-DD
---
# Bench — <name>

## The principal's seat
One paragraph: who the principal is in this hat, what they can decide, what they cannot, how the council should address them (never "you" in outputs).

## What this bench assesses
The noun, the typical efforts, two examples.

## The question the bench answers
score_label: <words>

### Drivers
| key | driver | weight | 9–10 | 5–6 | 0–2 |
| --- | --- | --- | --- | --- | --- |

### Standards
Thresholds, or "defaults per skills/scoring".

## Assessment outline
Subject sections in order; stakeholder order.

## Roster
| seat | layer | default relevance | why it sits |
| --- | --- | --- | --- |
(The seats/ folder is authoritative; this table is the readable index. `scripts/doctor.py` warns when they disagree.)

## Materials ladder
quick: …
standard: …
deep: …

## Intake
track: …
numbers: …
checklist: …

## Depth profiles
(optional; only the cells that differ from skills/convening)

## Model plan
(optional; the bench's default plan table per skills/run-planning)

## Primary sources in this field
What counts as T2 here; the registers, regulators, journals and databases a persona should check first.

## The other party
Who they are, what they may see, what they may not.

## Confidentiality
```

## After writing
Create `context/README.md`. Run `python3 scripts/doctor.py` and fix what it reports. Add the bench to the index in `council.md`. Tell the principal the roster in one compact table and the question in one line, then one screen: **Start the first effort (Recommended)** / **Adjust a seat** / **Done for now**.
