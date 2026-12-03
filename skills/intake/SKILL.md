---
name: intake
description: "Intake for a council round. On round 1 of an effort, walks the principal through short click-through screens in chat (review type, benchmark, success, the folders and files to read, the case, a confirmation card), with a paste-in form where buttons are unavailable, and writes brief.md. On round 2 and later, collects the principal's answers to the last round's requests first, then the trigger, new documents and scope, and applies carry-forward. Runs before the chair; never forms views."
---

# intake

The principal is busy. Let them click: short screens of multiple-choice questions, typing only where nothing can be offered, nothing asked that the conversation or the folder already answers, and every assumption shown before the run. Intake always happens in chat with the principal; a cloud round never interviews anyone.

## The effort folder
`benches/<bench>/efforts/<effort>/` holds everything for one effort:
```
brief.md                intake output, updated each round (answers accumulate in it)
documents/              supplied T1 material, with index.md (name, type, date received, pages)
ledger.json             current round's ledger (prior rounds archived under rounds/)
rounds/<round_id>/      per-persona files and the archived ledger for that round
score-history.json      one line per round
assessments/            assessment and principal-requests markdown per round
dashboards/             council-ledger HTML per round
briefings/              decks for the other party, when produced
```
Create the folder on first use. Slugs are short and lowercase (`acme`, `series-b`, `school-choice`). Round IDs are `r<N>-<YYYYMMDD>`.

## The materials gate (every convening, every depth)
Read the bench's `## Materials ladder` (see `skills/bench-design`): what supplied material each depth expects. Compare it with `documents/index.md` and the bench's `context/` folder. Then say, in one line, one of:
- **cleared**: the material the ladder names for this depth is present;
- **downgraded**: material for the requested depth is missing, so the convening runs one depth lower (say which items would restore it);
- **blind**: the principal asked to proceed anyway; the convening runs at the requested depth, the band widens per `skills/scoring`, every missing item becomes a Tier 0 request, and every output header carries "blind: <items>".
The principal chooses between downgraded and blind; the default is downgraded. A bench may make the gate hard (`materials_gate: hard` in its frontmatter), in which case blind is not offered and the convening stops until the material arrives.

## Depth
Every convening has a depth, `quick`, `standard` or `deep`, per `skills/convening`. Record it in `effort.depth` for a round and in the memo header for a consult. Ask only if neither the command's default nor the arguments settled it.

## Round 1: the interactive intake
The principal should be clicking, not reading. The general rules are in `skills/asking`; this is their fullest use. Intake is a short run of click-through screens in chat, each one a single `AskUserQuestion` call, with typing kept to a few short lines. Where `AskUserQuestion` is not available (a cloud session, claude.ai chat, another agent), send the paste-in form in `references/intake-form.md` instead and parse what comes back into the same brief.

### Before the first screen
1. Read the bench (`benches/<bench>/bench.md`) so the screens use its words: its noun, its other party, its horizon, its `reference_class_hint`. Read `benches/<bench>/context/`, the effort folder if one exists, and the conversation so far.
2. Prefill. Anything already known is not asked; it goes on the confirmation card at the end, where the principal can change it. Where a good guess exists, offer it as the first option, marked "(Recommended)".
3. Say in one line what is about to happen: "Six quick screens, mostly clicks. Anything you skip, I'll assume and show you before we run."

### Rules for every screen
- One `AskUserQuestion` call per screen: one to four questions, two to four options each, headers of twelve characters or fewer. The tool adds an "Other" box to every question, so free text is always one click away; never add an "Other" option yourself.
- Options are concrete and short, with a one-line description. Tailor them to the review type and to what the context folder says; the lists below are defaults, not scripts.
- Use `multiSelect` only where several answers can be true (outputs, folders, things to cover).
- Never ask what the conversation or the folder already answered. Never put more than four questions on one screen; split instead.
- If the principal answers with "Other" text that covers later screens, skip those screens.

### Screen 1: the review
| header | question | default options | notes |
| --- | --- | --- | --- |
| Review type | What is the council reviewing? | New venture or idea · Deal (PE, M&A, investment) · Company diligence or board review · Plan or initiative (marketing, GTM, ops) | "Other" covers a decision, a research question or a personal choice. |
| Your role | What is your role in it? | Founder or owner · Investor or deal team · Board member or advisor · Operator or functional leader | |
| Depth | How deep should it go? | Quick memo (minutes, a few seats) · Standard round (under an hour) · Deep round (hours, full council) | Preselect the command's default as Recommended. |
| Output | What should come out of it? | Dashboard and written assessment · Investment committee or board deck · One-page summary | multiSelect. |

Then match the review type to the bench. If the active bench's noun does not fit (a venture brought to an investor-deal bench), offer in one more screen: use the active bench anyway, switch to a bench that fits, or make a new bench from the matching preset (`skills/bench-design`). Review type to noun: new venture → idea; deal → deal; company diligence or board review → company; plan or initiative → initiative; decision → decision; research question → question.

### Screen 2: the benchmark (who this is compared against)
This screen sets the base rate (`skills/scoring`, step 1). It is the reason the council compares a funded healthcare platform with funded healthcare platforms and not with every LLC ever registered. Never skip it on a scored round.
| header | question | default options |
| --- | --- | --- |
| Sector | Which industry and sub-sector? | Two or three specific guesses from the context and the conversation ("Healthcare services: physician practice management", "B2B SaaS: HR tech") |
| Stage | What stage or size? | Venture: Idea or pre-revenue · Early revenue (under $1M) · Growing ($1–10M) · Scaled ($10M+). Deal or company: Under $10M revenue · $10–50M · $50–250M · $250M+. Plan or initiative: team, department, company-wide, multi-company |
| Ownership | How is it owned or funded? | Founder-owned or bootstrapped · Venture-backed · PE or sponsor-backed · Public or corporate |
| Geography | Where does it operate? | United States · North America · Europe · Global |

Then one optional click: "Name 3–5 comparable companies, funds or deals?" with options "Skip, let the council choose peers (Recommended)" and "I'll list them" (the list comes through Other).

### Screen 3: success
| header | question | default options |
| --- | --- | --- |
| Success | What does success look like, specifically? | Tailored. Venture: 10 paying customers who renew · Seed or Series A raised · Break-even · $1M ARR. Deal: 2.0x MOIC · 3.0x MOIC · 20% IRR · Beat the alternative use of capital. Diligence: Thesis holds, no deal-breakers · Valuation supported · Management plan credible. Plan or initiative: Hits its target metric · Launches on date and budget · Pays back inside the year |
| Horizon | Over what time frame? | 6 months · 12 months · 18–24 months · 3–5 years (preselect the bench's horizon) |
| Must clear | Any hard numbers it has to clear? | None beyond success · Margin floor · Growth floor · Budget or check-size cap (detail through Other) |

The success answer becomes the outcome the base rate must measure; write it into the brief exactly.

### Screen 4: materials (what the council reads)
Before this screen, look for candidates so the principal picks rather than types: the effort's `documents/` folder, the bench's `context/`, any folder in the workspace or connected drives whose name matches the effort, and connected sources (Google Drive, Notion, SharePoint, OneDrive, Box) searched by the effort's name. Offer up to four of the best matches.
| header | question | default options | notes |
| --- | --- | --- | --- |
| Read these | Which folders or files should the council read? | Up to four found candidates, each with a file count or date ("Drive: Acme diligence (14 files, updated Nov 28)") · "Nothing yet, files coming later" | multiSelect. Paths and links that were not found come through Other. |
| Skip these | Anything in there to leave out? | Nothing, read it all (Recommended) · Drafts and old versions · Anything older than 12 months | multiSelect. Other efforts' folders are always excluded; do not offer them. |
| Privacy | Who may see these files? | This effort only (Recommended) · Reusable across this bench | |

After the screen: list what was chosen in one line per source with a file count, register every file in `documents/index.md` (name, type, date, source path or link, read or ignore), and copy connector-only files into `documents/` as dated snapshots, because a cloud round may not have the connector. The chosen sources and exclusions go into the brief's **Materials scope**; seats read only those, the bench's `context/`, and public sources. Then run the materials gate (below) and say its result in one line.

### Screen 5: the case, in the principal's words (the only typing)
Some things cannot be clicked. Where the context lets you draft a candidate, offer it as a clickable option ("Use this: 'A roll-up of independent dermatology practices in the Southeast at 6–8x EBITDA'") with Other for the principal's own words. Otherwise ask in one short message with numbered blanks, each a single line, any of which may be left blank:
```
1. Name for this effort:
2. Exactly what should the council assess (one sentence):
3. The pitch, as its biggest fan would say it:
4. What you believe is true that the council should test:
5. What worries you most:
```
Then one click: "Anything the council must cover or leave out?" with options "No, use the bench's defaults (Recommended)" · "A competitor or rival" · "A regulator or jurisdiction" · "A seat to add or drop" (details through Other).

### Screen 6: confirm
Show the intake card, at most fifteen lines, with everything answered and everything assumed (assumptions marked "assumed"):
```
Effort: <name> · Review type: <type> · Bench: <bench>
Assess: <one sentence>
Benchmark: <sector, sub-sector> · <stage/size> · <ownership> · <geography> · peers: <list or "council chooses">
Success: <outcome> within <horizon> · must clear: <numbers or none>
Materials: <sources, file counts> · skipping: <exclusions> · gate: <cleared | downgraded | blind>
Depth: <depth> · Output: <outputs>
Assumed: <anything not answered>
```
Then one `AskUserQuestion` screen:
| header | question | options |
| --- | --- | --- |
| Ready? | Does this look right? | Looks right, plan the run (Recommended) · Change something · Save it, run later |
| Watch | Keep watching this between rounds? | No (Recommended) · Weekly · Monthly | 

Ask the watch question only on standard or deep. "Change something" asks which line, by a click on the lines of the card (multiSelect, up to four), then re-asks only those.

### Quick consults
A quick consult runs screens 1 and 2 only (depth is already quick), plus the one-line question if it was not in the ask. A quick memo still names its reference class when it gives odds.

## Round 2 and later: the screens
If a promoted consult memo or a watch brief triggered this round, read it first; its question is the trigger and its citations are registered as `E-` records before anything else.
Open by listing the open requests from the last round (`judgment_calls` without `answer`, gaps with `raised_to_principal: true` and status `not_found`, unresolved conflicts), by ID, Tier 0 first, one line each. Then, clickable where `AskUserQuestion` is available:
1. **Answers.** A multiSelect of up to four open Tier 0 and 1 items, "Which can you answer now?" The principal ticks them, then answers each in one line. Anything not ticked carries forward.
2. **Trigger.** "What prompted this round?" · New documents arrived · Something changed (market, deal, team) · A deadline is near · Refresh, time has passed.
3. **New materials.** The materials screen from round 1, offering only folders and files new or changed since the last round.
4. **Scope.** "Re-run every seat, or only the ones the trigger touches?" · Only what changed (Recommended) · Full re-run.
5. **Benchmark.** One click: "Same benchmark as last round?" · Yes (Recommended) · Change it. A changed benchmark is a new base rate, and the assessment says the movement came from the reference class, not the effort.
Without `AskUserQuestion`, ask the same items together in one message.

Then:
- Write each answer into the carried `J-` record (`answer`, `answered_at`, `answered_in_round`) and as a new T1 `E-` record with locator "principal answer, round N".
- Archive the prior ledger to `rounds/<prior_round_id>/ledger.json`.
- Apply carry-forward per `skills/evidence-ledger`: evidence, conflicts, gaps and judgment calls carry; findings, rulings and the prior assessment do not; evidence older than 90 days is re-verified; score history carries whole.
- Update `brief.md`: append a "Round N answers" section and the new trigger.

## Confidentiality
Documents and facts supplied for one effort are stored in that effort's folder and are never read during another effort's round. If a supplied document contains personal identifiers, note it in the index and instruct personas to use aggregate figures only. Benches may add rules of their own.

## Output: brief.md
```
# Brief — [Effort name]
Bench: [bench name] · Noun: [noun] · Review type: [type] · Other party: [who]
## Identity
What it is, who it is for, the exact thing to assess, the principal's role, slug
## Benchmark
industry, sub-sector, business model, stage or size, ownership or funding, geography, named peers (or "council chooses")
The reference class the base rate should start from, in one line (`skills/scoring`, step 1)
## Success
The outcome, the horizon, the hard numbers it must clear. This is the outcome the base rate must measure.
## The case as its proponents state it
## Beliefs to test
## Stated concerns
## Roster notes
Seats emphasized or excluded; rivals, jurisdictions, alternatives or experts to cover
## Materials scope
Sources read (path or link, file count), exclusions, confidentiality, and what is coming later
## Supplied documents
From documents/index.md
## Outputs requested
## Round parameters
round_number, round_id, date, depth, materials gate result, trigger, prior-round mode, horizon and weight changes, watch
## Assumed at intake
## Round N answers   (one section per later round, newest last)
J-012: [answer] · G-004: [answer] · …
```
Then tell the principal intake is complete in one line and run `skills/run-planning` in the same thread: the ceiling, the model plan, the estimate, the one-screen summary, and the principal's go. Only after the go does the chair start, or the cloud routine get fired.

## Principal-side evidence in the local thread
Intake and planning happen in the local thread, where the session may have browser tools the cloud does not: the app's built-in browser pane, and Claude in Chrome (the principal's own Chrome, with their logged-in sessions). Use them, with the principal's say-so, to gather what only the principal's side can reach before the round is fired: a LinkedIn or Instagram profile, a members-only register, a portal behind the principal's login, a page the cloud cannot open. Save what was read as a dated document in `documents/` (source URL, date, what was captured), register it in `documents/index.md` as principal-supplied material, and the round treats it as T1. Rules:
- **People: public and professional capacity only.** Role, tenure, employer, public statements, published work, company filings, what the person posts in a professional capacity. Never home addresses, family, health, private accounts or anything posted to a private audience, even when the principal's login could see it.
- Read only; never post, message, follow, connect, like or accept anything from the principal's accounts.
- Prefer the built-in browser for public pages; use Claude in Chrome only where the principal's login is the point, and say which in one line before opening it.
- Never enter credentials yourself; if a sign-in is needed, the principal does it.
