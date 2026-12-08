---
name: scoring
description: "How the chair scores a council round. Three numbers, never blended: the base rate for the right reference class (how often comparable efforts reach this goal, benchmarked by industry, sub-sector, stage, model and ownership, never against all businesses), the council outlook (that base rate moved by the bench's weighted drivers, each scored against peers in the reference class from cited findings), and evidence coverage (how much of the picture the council could verify, which widens the band but never lowers the odds). Drivers, weights and anchors come from the bench's scoring frame in bench.md. Read by the chair at synthesis."
---

# scoring

The score is a structured judgment, not a model output. Every number cites the findings that set it, so the principal can trace it back to evidence and disagree with a specific step.

## Three numbers, never blended
Every assessment reports three things, side by side, and never folds one into another:

1. **Base rate.** How often efforts in the reference class reach the goal in `score_label` over the horizon. A number with a denominator and a source ("38% of PE-backed US physician-practice platforms acquired 2012–2019 returned 2.0x or more; n = 214; E-031").
2. **Council outlook.** The `score` field. The base rate moved up or down by what the drivers show about this effort compared with its peers. This is the number on the dashboard, in the PR title and in `score_history`.
3. **Evidence coverage.** The share of the driver weight the council could assess on Corroborated or Supplied evidence, 0–100%. It sets the width of the band. It never moves the outlook.

Why: a single blended number confused two different things. Thin files read as bad odds, and generic failure statistics (every LLC ever registered) read as the odds for a funded operating company. A principal reading "25%" could not tell which.

## The frame comes from the bench
`benches/<bench>/bench.md` carries the scoring frame:
- `score_label`: what the outlook means, in words ("Probability of value creation over 3–5 years", "Likelihood this initiative delivers its objective by Q3"). Written on every output.
- `horizon`: the period the judgment covers.
- the **drivers table**: four to eight rows of `key | driver | weight | what earns 9–10 | what earns 5–6 | what earns 0–2`, weights summing to 100.
- optional **standards**: thresholds such as "an outlook above 75 requires at least half the drivers at 7 or higher with Corroborated evidence".
- optional `reference_class_hint`: the default comparison group for this bench (for example "PE-backed healthcare services platforms, US, $10–100M revenue"). The effort's benchmark from intake overrides it.

Weights may change for one effort only if the principal said so at intake; record any change in the assessment. If the bench has no frame (a seat-only bench made by hand), use the default frame in `skills/bench-design` and say so.

## Step 1. Set the reference class
Start from the **Benchmark** section of `brief.md`: the **Peer group** sentence the principal confirmed at intake, then industry, sub-sector, business model, stage and size, geography, ownership and funding, named peers. The confirmed peer group is the target rung: build the ladder up to it, use it when it has a sourced rate with n ≥ 30, and when it does not, widen one rung at a time and say in the assessment which rung was used and why. Never start from the broad end. Then read the `valuation-precedent` findings that carry a reference-class ladder.

Build the ladder from broad to narrow, one row per rung, and keep every rung in the ledger:
| rung | reference class | rate | denominator (n) | period | source IDs | used? |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | all firms of any kind | … | … | … | … | no: context only |
| 1 | the industry | | | | | |
| 2 | the sub-sector | | | | | |
| 3 | + stage or size band | | | | | |
| 4 | + business model and ownership / funding type | | | | | |
| 5 | + geography and period, or the named peer set | | | | | |

Rules:
- **Use the narrowest rung with a published, sourced rate and n ≥ 30.** If the narrowest rung has n < 30, blend it with the next rung up and say how.
- **Rung 0 is never the base rate** for anything beyond a pre-revenue solo idea. Statistics that count non-employer businesses, sole proprietorships or every LLC registered ("20% of businesses fail in year one", "90% of startups fail") may be quoted as context only, labelled as such.
- **Match the outcome to the goal.** A survival rate is not a success rate. If the bench asks about reaching a milestone, a return target or an objective, the base rate must measure that outcome (raised a Series A, returned 2.0x, hit plan) or the nearest proxy, with the gap named.
- **Match the population to the subject.** A funded company is compared with funded companies at its stage; a PE platform with PE platforms in its sector; a marketing plan with campaigns of its channel and budget band; an internal initiative with programs of its type in organizations of its size.
- **Watch survivorship both ways.** A peer set chosen for success inflates the rate; a population full of businesses that were never trying to scale deflates it. Name which way the chosen rung leans.
- **No score without a peer group.** A weighted driver total is not a probability. If the brief has no peer group (an effort from before 1.5.0), build one from the Benchmark section, state it in the assessment, and offer the principal a confirmation at the next intake (`skills/intake`, round 2, the rescore click).
- **No published rate at any useful rung:** say so, give the nearest analogue with why it is weak, use 50% as a neutral prior, mark `base_rate.basis: "neutral prior"`, and add ±5 to the band. Never fall back to rung 0.

Record the result in `assessment.base_rate` (schema in `skills/evidence-ledger/references/schema.md`).

## Step 2. Score the drivers against peers
For each driver, list the headline and supporting findings tagged with that driver (`finding.driver`). Weigh stakeholder findings alongside analyst findings; a constituency's stated intent to walk, block or build its own is evidence.

Score 0–10 **relative to the reference class**: 5 means typical of the peers the base rate was drawn from, not "average of all businesses". Read the bench's anchors in that light: "20% EBITDA margin" is strong in one sub-sector and median in another, and the valuation, financial and market seats should have said which. Give a two-sentence rationale citing finding IDs and the peer benchmark used, and say what would move it one point either way.

**Unknown is not weak.** A driver with no findings, or findings only at Inferred, scores 5 (typical of peers) with `assessed: false`, and the band widens per step 4. Absence of supplied material is a gap and a request to the principal, not a low score. Only evidence that the effort is worse than its peers lowers a driver. Where a bench anchor describes missing evidence at 0–2 (for example "asserted by the founder only"), apply it only when the council looked and found nothing (searched, asked the other party, checked the registers), and say so in the rationale; when the council simply had nothing to read, score 5 unassessed.

## Step 3. Move the base rate to the outlook
1. Driver index = Σ(weight × score) / 10, a number 0–100 where 50 means "typical of the reference class".
2. Adjustment in log-odds: `logit(outlook) = logit(base_rate) + k × (driver_index − 50) / 50`, with `k = 1.5`. In plain terms: an effort typical of its peers keeps the base rate; one at the top of every driver moves it about as far as a strong analyst would (a 30% base rate goes to about 66%; a 60% base rate to about 87%); one at the bottom moves it down by the same distance.
3. Round to an integer. Clamp to 2–98.
4. Compute it with `python3 scripts/score.py --base-rate <rate> --drivers <json>` rather than by hand; it also returns coverage and the band lines it can count.
5. Show the arithmetic in one line in the assessment ("base 30% · driver index 68 · outlook 42%").

The chair may override the formula by up to 10 points when a single finding the drivers do not capture changes the odds (a signed LOI, a lost licence). Record the override and the finding ID in `assessment.override`; never override to make the number feel right.

## Step 4. Evidence coverage and band
1. Coverage = the sum of weights of drivers with `assessed: true` and at least one Corroborated or Supplied (T1) finding, as a percentage of 100.
2. Band: start at ±5. Add ±3 if more than half the headline findings rest on T3 evidence; ±3 if the Evidence Auditor demoted any headline; ±4 if a load-bearing gap is open; ±3 for each driver scored unassessed (cap +12 from this line); ±5 if the base rate is a neutral prior. Cap at ±25. Record the rationale.
3. State coverage next to the outlook every time it is shown: "Outlook 42% ±14 · base rate 30% (PE-backed US dental platforms) · coverage 55%".
4. When coverage is under 50%, the verdict leads with what would raise it (the documents or answers from the principal), and the requests list carries those items at Tier 0 or 1.

## Step 5. Verdict and the rest
- Verdict: two to four paragraphs in the chair's neutral voice, following the bench's assessment outline section by section. Open with the three numbers and the reference class in one sentence. Then where this effort sits against its peers and why. No hedging clichés; name the trade-offs.
- Fill `top_movers` (three findings that moved the outlook most from the base rate), `biggest_stakeholder_risk`, `what_would_raise` (three specific things, at least one the principal could supply or do).
- Write `assessment.label` from `score_label`, append to `score_history` (outlook, band, base rate, coverage), and on a later round state the movement and whether it came from the base rate, the drivers or coverage.

## Standards
- Apply the bench's standards. Where the bench is silent: an outlook above 75 requires at least half the drivers at 7 or higher with Corroborated evidence; a band wider than ±15 leads with what would narrow it.
- Never let a driver score rest on a single Inferred finding; score it at the evidence's level and say so.
- Never present the base rate as the outlook, and never present rung 0 as either.
- Never quote a rate without its reference class and denominator.
