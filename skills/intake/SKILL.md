---
name: intake
description: "Intake for a council round. On round 1 of an effort, leads the principal through click-through screens in chat, goal first: what they are trying to solve for, the materials, a path card that says back how the council will get there, the decision and its options, a narrow peer group confirmed once, success, the principal's own numbers, who decides, the output, and a confirmation card. The goal picks a track (deal, launch, decision, pricing or initiative, research) that tailors the later screens. Paste-in form where buttons are unavailable. On round 2 and later: the last-time card, a reframe check, answer tiles for the open requests, the trigger, new materials and scope. Writes brief.md. Runs before the chair; never forms views."
---

# intake

The principal is busy and may not know what the council needs. Intake leads: it asks what they are trying to solve for, reads what they have, says back the path, and then asks only what the files could not answer, as clickable tiles. Typing is for what cannot be offered. Every assumption is shown before the run. Intake always happens in chat with the principal; a cloud round never interviews anyone.

Why it is built this way: in early rounds the questions that set the frame (what a day of the principal's time is worth, what a cost figure includes, which buyers to test, which document governs, how returns are measured, who reads the output) surfaced mid-round as requests, and the peer group drifted broad. Intake now asks them up front, in plain words, prefilled from the files.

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
Every convening has a depth, `quick`, `standard` or `deep`, per `skills/convening`. Record it in `effort.depth` for a round and in the memo header for a consult. Ask only if neither the command's default nor the arguments settled it (screen 9).

## Plain words (every screen, every round)
The principal answers in seconds only if the question reads like a colleague asking it.
- No engine vocabulary on a screen: never "T1", "ledger", "J-012", "reference class", "rung", "seat", "second lead from outside". Say "the documents", "your answer from last time", "who we compare against", "the council", "a second facilitator you hire vs one from your team".
- Every option's description says what choosing it means or costs ("Narrower: more relevant, fewer data points").
- Every question that asks for a number or a fact the principal may not know has a **"Not sure, council estimates"** tile. Choosing it records an assumption, shows it on the card, and makes it a request to confirm.
- Never ask what the files or the conversation already answered; put it on the card instead.

## The tracks
The goal (screen 1) picks a track. The screen order is the same for everyone; the track changes the drafted options on screens 4 to 8 and the number tiles on screen 7. Infer the track from the goal, the bench's noun and the files; show it on the path card; the principal can change it there.

| Track | Typical goal | Peer group shape (screen 5) | Success measures offered (screen 6) | Number tiles (screen 7) |
| --- | --- | --- | --- | --- |
| **Deal or investment** | buy, invest, approve, set terms | sponsor or acquirer deals in the sub-sector, size band and period ("PE-backed US dental platform add-ons, $5–50M revenue, 2015–2025") | IRR · MOIC · beat the alternative use of capital · thesis holds | the document that governs (LOI, revised offer, latest model) · base-case EBITDA or revenue and its source · hold period, exit multiple, fees, distribute or hold cash · corporate or overhead load · which fund or vehicle and how it is funded |
| **Product or offer launch** | launch, grow, enter a market | comparable launches by firms of the same size, channel and buyer ("independent US design studios launching a subscription offer") | paying customers by a date · revenue by a date · payback · renewal | price and how it was set · cost to deliver and what it includes · list or audience size · conversion assumption · hours of the principal's time per unit |
| **Big decision** | hire, expand, partner, exit, restructure | firms of the same type and size that made this move | target metric hit · cost of being wrong · reversible or not | value of a day of the principal's time · budget cap · what is given up · deadline that forces the call |
| **Pricing or initiative** | set a price, run a program, change a process | programs of this type in organizations of this size | hits its target · launches on time and budget · pays back inside the year | current price and its history · volume · cost per unit and what it includes · who approved the last price |
| **Research question** | understand, size, explain | none: no score, so no peer group (skip screen 5) | a clear answer with stated confidence | skipped unless the question is numeric |

A bench may refine its track in `bench.md` with an `## Intake` section: `track: <one of the above>`, extra number tiles (`numbers: value of a day of the principal's time; list size`), and the documents the materials screen should ask about (`checklist: QoE; LOI; model`). Without it, use the track defaults above and the bench's `## Materials ladder`.

## Round 1: the interactive intake
The general rules are in `skills/asking`; this is their fullest use. Each screen is one `AskUserQuestion` call: one to four questions, two to four options each, headers of twelve characters or fewer. The tool adds an "Other" box to every question; never add an "Other" option yourself. Use `multiSelect` only where several answers can be true. Where `AskUserQuestion` is not available (a cloud session, claude.ai chat, another agent), send the paste-in form in `references/intake-form.md` instead and parse the reply into the same brief.

### Before the first screen
1. Read the bench (`benches/<bench>/bench.md`) so the screens use its words: its noun, its other party, its horizon, its `reference_class_hint`, its `## Intake` section if any. Read `benches/<bench>/context/`, the effort folder if one exists, and the conversation so far.
2. Prefill. Anything already known is not asked; it goes on the card. Where a good guess exists, offer it first, marked "(Recommended)".
3. Say in one line what is about to happen: "About eight quick screens, mostly clicks. I'll read your files after the second one so the rest come prefilled. Anything you skip, I'll assume and show you before we run."

### Screen 1: the goal
Start with what the principal is trying to solve for, not with what kind of thing it is.
| header | question | default options |
| --- | --- | --- |
| Goal | What are you trying to solve for? | Make a go / no-go call · Choose between options · Set a price, terms or structure · Launch or grow something (product, offer, market) |
| Then | What happens with the answer? | I commit money or time · I present it to a board, IC or client · I change our plan · I just need to understand it |
| Who reads | Who will read what the council produces? | Just me · My team · A board, IC or investors · A client or partner |
| Deadline | Is there a date this has to be ready by? | No fixed date · This week · In 2–4 weeks · A specific date (type it) |

"Fix a problem" and "understand a market" come through Other; draft from what was typed. The goal and "then" pick the track; "understand" picks research. If the active bench's noun does not fit the goal (a launch brought to an investor-deal bench), offer one more click: use this bench anyway, switch to a bench that fits, or make a new bench from the matching preset (`skills/bench-design`).

### Screen 2: materials (read before asking more)
Before this screen, look for candidates so the principal picks rather than types: the effort's `documents/` folder, the bench's `context/`, any folder in the workspace or connected drives whose name matches the effort, and connected sources (Google Drive, Notion, SharePoint, OneDrive, Box) searched by the effort's name. Offer up to four of the best matches.
| header | question | default options | notes |
| --- | --- | --- | --- |
| Read these | Which folders or files should the council read? | Up to four found candidates, each with a file count or date ("Drive: Acme diligence (14 files, updated Nov 28)") · "Nothing yet, files coming later" | multiSelect. Paths and links that were not found come through Other. |
| Not yet | Which of these exist but aren't in the files yet? | Up to four items from the track's checklist and the bench's ladder that were not found ("Last 12 months of actuals", "Pricing history", "Client list", "The signed LOI") | multiSelect. Each ticked item becomes a day-one request in the brief, not a mid-round surprise. |
| Accounting | Should the council read your accounting data? | Yes, read-only, this effort only · Not this round (Recommended when no accounting connector is attached) | Ask only when an accounting connector (QuickBooks, Xero) is attached or the track needs actuals. Pull only what the effort needs; never payroll or one person's pay. |
| Privacy | Who may see these files? | This effort only (Recommended) · Reusable across this bench | |

After the screen: register every chosen file in `documents/index.md` (name, type, date, source path or link, read or ignore), and copy connector-only files into `documents/` as dated snapshots, because a cloud round may not have the connector. **Then read them.** Pull out everything the later screens ask: the options on the table, prices, costs and what they include, dates, the governing document, base-case numbers, named buyers and stakeholders. Run the materials gate and say its result in one line.

### Screen 3: the path card
Say back, in four lines, what the council understood and how it will get there:
```
Goal: <what the principal is solving for, in their words>
Path: <the route: which options get compared, against whom, tested with which buyers or numbers>
Council will: <the three or four things it will do: price the options, size the market, stress-test the plan>
You'll get: <the outputs, for whom, by when>
```
Then one screen:
| header | question | options |
| --- | --- | --- |
| Path | Is this the right path? | That's the path (Recommended) · Adjust it · Wrong goal, start over |
| Track | (only when the track is a close call) Which kind of question is this? | The two likeliest tracks, the inferred one Recommended |

"Adjust it" offers the card's four lines as a multiSelect and re-asks only those. "Wrong goal" returns to screen 1. This card is the clarity check: a wrong goal is caught here, not in round 2.

### Screen 4: the decision and its options
| header | question | default options |
| --- | --- | --- |
| Decide | What exactly should the council help you decide? | Two or three drafted from the path card and the files, as full sentences ("Which two subscription tiers to launch first, and at what price") |
| Options | Which options are on the table? | multiSelect, up to four drafted from the files and the conversation ("Keep in-person only", "Add a 90-day virtual cohort", "License the content to partners") |
| Settled? | Is the question settled, or still forming? | Settled, assess it as framed (Recommended) · Still forming, suggest sharper framings |

"Still forming" tells the chair to propose up to two reframings in the assessment; it is not a pivot.

### Screen 5: who we compare against (the peer group)
This sets the base rate (`skills/scoring`, step 1). The council compares the effort with efforts like it, in its industry, at its size, with its model, never with every business. Skip only on the research track.

Draft **one specific peer group** in a single sentence from the files, the bench's `reference_class_hint` and screens 1 to 4: sub-sector, size band, model and ownership, geography and period. Then draft one broader and one narrower version.
| header | question | default options |
| --- | --- | --- |
| Compare to | Who should the council compare this against? | "<the drafted sentence>" (Recommended) · "<broader version>" · "<narrower version>" |
| Peers hit | What outcome should count as success among those peers? | Matched to the success measure (screen 6 prefills from this): "Returned 20% IRR or more" · "Reached 10 paying customers in 12 months" · "Hit its target metric" |
| Named | Any specific companies, deals or firms to compare against? | Suggest 5 for me to confirm (Recommended) · I'll name them · Let the council choose |

Each peer-group option's description explains the trade-off in plain words: "Narrower: more relevant, fewer data points. The council widens only if fewer than 30 comparable cases have published results, and says so." "Suggest 5" means the council lists five named peers on the card for the principal to keep or strike. The confirmed sentence goes into the brief's **Peer group** line exactly; the chair starts the reference-class ladder from it and never drops below it without saying why.

### Screen 6: success
| header | question | default options |
| --- | --- | --- |
| Success | What does success look like, specifically? | The track's measures, prefilled from screen 5, with numbers drafted from the files |
| Horizon | Over what time frame? | 6 months · 12 months · 18–24 months · 3–5 years (preselect the bench's horizon) |
| Must clear | Any hard numbers it has to clear? | None beyond success · Margin floor · Growth floor · Budget or check-size cap (detail through Other) |
| Returns | (deal track only) How should returns be measured? | Drafted from the files ("5-year hold, exit at entry multiple, cash distributed yearly") (Recommended) · Hold cash to exit · I'll specify |

The success answer is the outcome the base rate must measure; write it into the brief exactly.

### Screen 7: your numbers and assumptions
| header | question | default options |
| --- | --- | --- |
| Base case | Should the council use your numbers as the base case, or test them? | Use mine, show the council's beside them (Recommended) · Test them, the council's numbers lead · Use mine only |

Then up to three of the track's number tiles (and the bench's `numbers:`), **only the ones the files did not answer**, each as tiles with "Not sure, council estimates". Draft brackets from the files and the track; examples:
- What is one day of your time worth? $1,000 or less · $1,000–3,000 · $3,000 or more · Not sure, council estimates
- What does the cost figure include? (multiSelect) Travel and hotels · Contractors or co-facilitators · Materials and tools · Venue, food, or your own time (detail through Other)
- How was the current price set? Benchmarked against others · Cost plus a margin · What a client paid · A judgment call
- Which document governs? The LOI · The revised offer · The latest model
- Base-case EBITDA: "Use $X from the QoE dated <date>" (Recommended) · Use the seller's figure · Not sure, council estimates

Numbers found in the files are shown on the card with their source, not asked. Split into a second screen rather than exceed four questions.

### Screen 8: who decides, and the case
| header | question | default options |
| --- | --- | --- |
| Say yes | Who has to say yes for this to work? | multiSelect, drafted from the files and the bench's roster: buyers or clients · a board, IC or partner · a regulator · the team who delivers |
| Test with | Which buyers or groups should the council test this with? | multiSelect, drafted segments ("Existing clients", "Small firms buying for themselves", "Department heads with a budget") |
| The case | What's the strongest case for it? | "Use this: <drafted pitch>" (Recommended) · I'll say it differently |
| Worry | What worries you most? | Two or three drafted worries from the files and the conversation, multiSelect |

Then one click: "Anything the council must cover or leave out?" · No, use the bench's defaults (Recommended) · A competitor or rival · A regulator or jurisdiction · A seat to add or drop (details through Other). If nothing could be drafted for the case, ask in one short message with at most three one-line blanks (the pitch, the belief to test, the worry), any of which may be left blank.

### Screen 9: the output
| header | question | default options |
| --- | --- | --- |
| Depth | How deep should it go? | Quick memo (minutes, a few seats) · Standard round (under an hour) · Deep round (hours, full council) (preselect the command's default) |
| Format | What should come out of it? | Dashboard and written assessment · IC or board deck · One-page summary · A brief for a client or partner (multiSelect) |
| Detail | How much detail up front? | Decision summary first, working detail in the appendix (Recommended) · Full working detail throughout |
| Template | (only when a deck is chosen) Is there a house template? | No, use the council's layout (Recommended) · Yes, it's in the files · I'll send it |

"Decision summary first" applies `skills/assessment-output` (lighter decks): plain words, no internal IDs in headlines or body, at most ten slides before the appendix.

### Screen 10: confirm
Show the intake card, at most fifteen lines, with everything answered and everything assumed (assumptions marked "assumed"):
```
Effort: <name> · Track: <track> · Bench: <bench>
Goal: <goal> · then: <what happens with the answer>
Path: <one line>
Decide: <the decision> · options: <list>
Compare to: <peer group sentence> · named: <list or "council chooses">
Success: <outcome> within <horizon> · must clear: <numbers or none>
Your numbers: <base case choice> · <each number with source or "assumed">
Who says yes: <list> · test with: <list>
Materials: <sources, file counts> · not yet: <items> · gate: <cleared | downgraded | blind>
Output: <depth> · <formats> for <readers> by <deadline> · <detail>
Assumed: <anything not answered>
```
Then one screen:
| header | question | options |
| --- | --- | --- |
| Ready? | Does this look right? | Looks right, plan the run (Recommended) · Change something · Save it, run later |
| Watch | Keep watching this between rounds? | No (Recommended) · Weekly · Monthly |

Ask the watch question only on standard or deep. "Change something" offers the card's lines as a multiSelect (up to four), then re-asks only those screens. Seats, models and the budget come next, in run planning, which the card hands to directly.

### Quick consults
A quick consult runs screen 1 (the goal) and screen 5 (the peer group) only, plus the one-line question if it was not in the ask; depth is already quick. A quick memo still names its peer group when it gives odds.

## Round 2 and later
If a promoted consult memo or a watch brief triggered this round, read it first; its question is the trigger and its citations are registered as `E-` records before anything else.

### Screen 1: last time, and is this still the question?
Show the last-time card, four lines:
```
Last round (<round_id>): <the decision, as framed>
Success: <outcome> within <horizon> · compared to: <peer group>
Outlook: <score> ±<band> · base rate <base rate> · coverage <coverage>
Open: <count> requests, <count> must-have
```
| header | question | options |
| --- | --- | --- |
| Question | Is this still the question? | Same question (Recommended) · Sharpen it: "<variant drafted from last round's findings>" · Sharpen it: "<second variant>" · The question changed |

"The question changed" (or a sharpened variant that changes the decision) re-runs round 1 screens 3 to 6 only (path card, decision, peer group, success), prefilled from the brief, and records the reframe in the brief and the ledger's `effort` block. The assessment then says the movement came from a reframe, not from the effort. Draft the variants from last round's top findings and the principal's answers ("Which subscription tiers to sell, at what price, and how the market for them looks").

If the last round was scored without a peer group (no `base_rate` in its assessment, or a score that was a weighted driver total), add one click: "Last round's score wasn't measured against a peer group. Rescore against one this round?" · Yes, confirm a peer group (Recommended) · Not now. Yes runs round 1 screen 5.

### Screen 2: answers
List the open requests from the last round (`judgment_calls` without `answer`, gaps with `raised_to_principal: true` and status `not_found`, unresolved conflicts) in plain words, Tier 0 first, one line each, with the ID in brackets at the end. Then:
1. **Which can you answer now?** A multiSelect of up to four open Tier 0 and 1 items.
2. **Each ticked item as tiles.** Wherever the answer can be offered, offer it: the options the judgment call already lists, brackets for numbers, yes / no / partly for facts, and always "Not sure, council estimates". Free text only through Other. Split into screens of four.
Anything not ticked carries forward.

### Screen 3: what's new
| header | question | options |
| --- | --- | --- |
| Trigger | What prompted this round? | New documents arrived · Something changed (market, deal, team) · A deadline is near · Refresh, time has passed |
| New files | Any new files to read? | Up to four folders or files new or changed since the last round · Nothing new |
| Scope | Re-run every seat, or only the ones the trigger touches? | Only what changed (Recommended) · Full re-run |
| Compare to | Same peer group as last round? | Yes (Recommended) · Change it (asked only when screen 1 did not already re-run screen 5) |

A changed peer group is a new base rate; the assessment says the movement came from the comparison, not the effort. Without `AskUserQuestion`, ask the same items together in one message.

Then:
- Write each answer into the carried `J-` record (`answer`, `answered_at`, `answered_in_round`) and as a new T1 `E-` record with locator "principal answer, round N". A "Not sure, council estimates" answer is recorded as such and the request stays open at a lower tier.
- Archive the prior ledger to `rounds/<prior_round_id>/ledger.json`.
- Apply carry-forward per `skills/evidence-ledger`: evidence, conflicts, gaps and judgment calls carry; findings, rulings and the prior assessment do not; evidence older than 90 days is re-verified; score history carries whole.
- Update `brief.md`: append a "Round N answers" section, the trigger, and any reframe.

## Confidentiality
Documents and facts supplied for one effort are stored in that effort's folder and are never read during another effort's round. If a supplied document contains personal identifiers, note it in the index and instruct personas to use aggregate figures only. Accounting data is pulled only to the extent the effort needs it; never payroll, compensation or one person's pay. Benches may add rules of their own.

## Output: brief.md
```
# Brief — [Effort name]
Bench: [bench name] · Noun: [noun] · Track: [track] · Other party: [who]
## Goal and path
Goal: what the principal is solving for · Then: what happens with the answer
Path: the route, as confirmed on the path card · Council will: the work · Deliver: outputs, readers, deadline
## Decision
The exact decision, the options on the table, settled or still forming
## Identity
What it is, who it is for, the principal's role, slug
## Benchmark
Peer group: [the confirmed sentence, exactly] · named peers: [list or "council chooses"]
industry, sub-sector, business model, stage or size, ownership or funding, geography, period
## Success
The outcome, the horizon, the hard numbers it must clear, and (deal track) how returns are measured. This is the outcome the base rate must measure.
## Principal's numbers
Base case: [use mine, council beside | council leads | mine only]
One line per number: value, what it includes, source (document and date, or "principal, intake") or "assumed: council estimates"
## Who decides
Who has to say yes; buyers or groups to test
## The case as its proponents state it
## Beliefs to test
## Stated concerns
## Roster notes
Seats emphasized or excluded; rivals, jurisdictions, alternatives or experts to cover
## Materials scope
Sources read (path or link, file count), exclusions, confidentiality, accounting data (read or not, and what), what is coming later
## Day-one requests
The "not yet" items from the materials screen and every "Not sure, council estimates" answer, each to be raised to the principal as a request
## Supplied documents
From documents/index.md
## Outputs requested
Formats, readers, deadline, detail (decision summary first | full), template
## Round parameters
round_number, round_id, date, depth, materials gate result, trigger, prior-round mode, horizon and weight changes, watch
## Assumed at intake
## Round N answers   (one section per later round, newest last)
Reframe: [none | the new question] · J-012: [answer] · G-004: [answer] · …
```
The chair raises every **Day-one request** as a `gaps[]` record with `raised_to_principal: true` in phase 1, so the requests list carries them from the first round.

Then tell the principal intake is complete in one line and run `skills/run-planning` in the same thread: the ceiling, the seats and a model per seat, the estimate, the one-screen summary, and the principal's go. Only after the go does the chair start, or the cloud routine get fired.

## Principal-side evidence in the local thread
Intake and planning happen in the local thread, where the session may have browser tools the cloud does not: the app's built-in browser pane, and Claude in Chrome (the principal's own Chrome, with their logged-in sessions). Use them, with the principal's say-so, to gather what only the principal's side can reach before the round is fired: a LinkedIn or Instagram profile, a members-only register, a portal behind the principal's login, a page the cloud cannot open. Save what was read as a dated document in `documents/` (source URL, date, what was captured), register it in `documents/index.md` as principal-supplied material, and the round treats it as T1. Rules:
- **People: public and professional capacity only.** Role, tenure, employer, public statements, published work, company filings, what the person posts in a professional capacity. Never home addresses, family, health, private accounts or anything posted to a private audience, even when the principal's login could see it.
- Read only; never post, message, follow, connect, like or accept anything from the principal's accounts.
- Prefer the built-in browser for public pages; use Claude in Chrome only where the principal's login is the point, and say which in one line before opening it.
- Never enter credentials yourself; if a sign-in is needed, the principal does it.
