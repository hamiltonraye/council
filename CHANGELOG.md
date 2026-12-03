# Changelog

## 1.4.0 — 2026-12-03
- **Scores are benchmarked against real peers, not all businesses.** Every scored round now reports three numbers side by side: the **base rate** (how often comparable efforts reach this goal, from the narrowest peer group with published data: same industry, sub-sector, stage or size, model and ownership), the **council outlook** (that base rate moved up or down by the bench's drivers, each scored against those peers), and **evidence coverage** (how much of the picture the council could verify). The valuation seat now builds a reference-class ladder from broad to narrow, with the rate, sample size and source at each rung, and statistics that count every LLC or non-employer firm are context only, never the base rate. A survival rate can no longer stand in for a success rate. `scripts/score.py` does the arithmetic. Why: a founder and a PE investor were both shown 20–30% odds that came from all-business failure statistics, which say nothing about a funded operating company in their sector.
- **Missing evidence no longer reads as bad odds.** A driver the council could not assess scores as typical of its peers and widens the band, instead of dragging the outlook down. Only evidence that the effort is worse than its peers lowers a driver. Why: rounds run without supplied documents were scoring low because the file was thin, not because the effort was weak.
- **Interactive intake.** Round 1 intake is now a few click-through screens in chat (review type, benchmark, success, the folders and files to read, a few lines on the case, and a confirmation card), with a paste-in form (`skills/intake/references/intake-form.md`) where buttons are unavailable. The materials screen finds candidate folders and files in the workspace and connected drives so the principal picks instead of typing paths, and records what to skip. Later rounds tick which open requests can be answered now. Why: the council is used for ventures, deals, diligence, marketing plans and more, and the old one-message batch was a wall of text that did not ask who to benchmark against or what to read.
- Ledger: `assessment` gains `base_rate` (with its ladder), `driver_index`, `coverage` and `override`; drivers gain `assessed` and `peer_benchmark`; `score_history` rows gain `base_rate` and `coverage`. `score` is still the headline number and now means the outlook. Existing ledgers need no change; the dashboard shows the new fields only when present and `build_dashboard.py` warns when a new round lacks them.
- Benches: every preset gains `reference_class_hint`, the bench's usual peer group, and the doctor warns when a bench has none. Existing benches keep working; add the line to get better base rates.
- The dashboard, assessment, briefing deck and round PR title show the base rate and coverage beside the outlook, and the narrative view shows who the effort was benchmarked against.

## 1.3.3 — 2026-12-01
- **Hamilton Raye copy.** Repository references (the workspace template, the plugin marketplace, setup steps) now point at `hamiltonraye/council` and `hamiltonraye/council-workspace`, so AI Executive Bootcamp attendees set up from Hamilton Raye's repositories. The README's install step starts from GitHub's **Use this template** button, so nobody needs a terminal to make a workspace. Engine behavior is unchanged from 1.3.2. Why: attendees get one place to start, and updates come from the copy Hamilton Raye checks.
- Workspace template 1.3.3: the engine link in the workspace `CLAUDE.md` names the new repository. The doctor offers to copy it over after the update.

## 1.3.2 — 2026-10-25
- **The dashboard is published as a page, every time.** Every round close, and every consult that builds a dashboard, now delivers the dashboard twice: as a published claude.ai page (a link in the reply and in the pull request) and as the HTML file. `build_dashboard.py --artifact` writes the page version with a specific title ("Acme Round 2 Ledger") and a layout that fits a phone. Before anything is published, it lists personal emails and phone numbers for review, and `--redact` removes them. In the cloud, where publishing is not available, the local thread publishes the page when the round lands. Why: the page opens anywhere with one tap, and the file stays as the record.
- The dashboard fits phone width (narrow-screen layout for the header and the numbers strip).

## 1.3.1 — 2026-10-24
- **Thread swap at 60 and 80 percent.** At every safe moment the home thread reads how full its context window is. At 60 percent it offers a one-click swap to a fresh thread; at 80 percent it recommends it and starts no new round in the old thread until the principal chooses. Why: a full thread slows down and loses detail when the app summarizes it, and the thread can now see that coming instead of guessing.
- **Account headroom on the budget screen.** Run planning reads the account's limits: which models' weekly allowances are used up, and how much extra usage is left under the monthly limit. If a run would hit that limit partway through, the plan says so before the go, with the choices (raise the limit, move seats to another model, go lighter, or wait for the reset). Why: a round that reaches the spend limit stops silently in the cloud.
- The cloud routine's connector check matches connectors by id, not name, and ignores local-only tools.
- Workspace template 1.3.1: the home-thread paragraph names the 60 and 80 percent rule. The doctor offers to copy it over after the update.

## 1.3.0 — 2026-10-24
Lessons from the first cloud rounds, built into the engine.
- **Budget first.** Every standard or deep run (and any consult with more than three seats) is planned with the principal before anything is spent: a dollar ceiling, the seats, a model per seat with one line of why, an estimate from measured costs, and a one-screen summary of the job and what it delivers. Nothing is dispatched until the principal says go (`skills/run-planning`). The plan is written into the brief as a `### Model plan` table, and the chair sends each seat out on the model it names. Why: a deep round can cost $90 or $500 depending on the models, and the principal should choose that, not discover it.
- **Cost receipts.** `scripts/cost_report.py` reads the session's own transcripts, prices every message per model, and compares the result with the plan, phase by phase. Every round's close includes the receipt, with a reason for any phase that went over. Why: the next plan starts from real numbers.
- **Plain words when a run stalls.** The receipt and the home thread detect a monthly spend limit, used-up credits, a plan limit or a network failure, and say what stopped the run and how to resume it. Why: a cloud round that hit the spend cap stopped silently, with no PR and no message.
- **Three seats per turn.** Web search is capped at 200 calls per chair turn across every subagent, so the chair now sends seats out in groups of at most three, each with its own search budget. Why: ten analysts launched at once shared one allowance and ran dry.
- **Network check.** A cloud round proves it can open web pages before dispatching anyone, and stops with a BLOCKED pull request if it cannot. Why: an environment with Limited network made every page fetch fail and the round produced drafts from search snippets.
- **Resuming a stopped round.** `resume <bench>/<effort> <round_id>` continues on the round's branch, keeps every merged phase, and treats unmerged seat files as drafts to verify.
- **Every round delivers the dashboard and the ledger.** The close (`skills/round-close`) builds them, sends them to the principal (SendUserFile where available) and links them in the PR. Why: the dashboard is the thing people read, and it was sometimes left in the branch.
- **Questions on material pivots, and only then.** When a premise turns out false, the milestone cannot be reached as framed, or a new fact flips the question, the chair stops and asks (locally a question; in the cloud a `QUESTION.md` and a PR titled `QUESTION: …`) instead of finishing on the old frame. Ordinary findings never stop a round.
- **Plan locally, then fire.** Intake and planning always happen in the local thread. A cloud round fired without an approved plan stops with `PLAN NEEDED`.
- **Local browser for the principal's side.** In the local thread the council may use the built-in browser, or Claude in Chrome for logged-in sources such as LinkedIn, to gather principal-side evidence before a round, saved as documents. Facts about people stay within their public and professional capacity.
- **Thread swap.** `/council-swap` (`skills/thread-swap`) hands a long home thread to a fresh one with the full live state (effort, round, phase, open asks, pending decisions, running cloud sessions), and the old thread can then be archived. The home thread offers it when it gets long.
- **Cloud routines at setup.** `/council-setup` now creates the round routine (and the watch routine when needed) through `RemoteTrigger`, on an environment with Full network access, after checking the Claude GitHub app, and records the routine, environment and connectors in `council.md` (`skills/cloud-routines`). `docs/cloud-setup.md` explains the search cap, the network requirement, the spend cap, branch-name suffixes and why a run marked "succeeded" may still be working.
- **Doctor.** Checks the engine version against the latest release on every thread's first turn (with Update now, Skip, Remind me in 3 days), the workspace `CLAUDE.md` and `AGENTS.md` against the template, the `## Cloud` records, the shape of each brief's model plan, seat frontmatter, and waiting QUESTION or BLOCKED files. `/council-doctor` adds live checks of each routine: it exists, is enabled, runs on the recorded Full-network environment, and carries the connectors the local session has. Exit code 3 now means an update is available.
- **Workspace template 1.3.0.** `CLAUDE.md` runs the doctor's quick check on the first turn of every new thread and describes the home thread; `AGENTS.md` points at the engine's rules. What a workspace needs: update the engine pointer, copy both template files over (the doctor offers it), and add `environment:`, `github_app:` and `connectors:` lines under `## Cloud` in `council.md` (`/council-doctor` fills them). Existing ledgers and benches need nothing.
- `orchestrator/orchestrate.md` and `orchestrator/watch.md` changed materially (plan check, network check, groups of three, resume, question, close). Routine prompts that reference the files pick this up at the next fire; anyone who pasted a copy into a routine should re-paste it.

## 1.2.2 — 2026-10-22
- The update prompt now shows the release notes between your version and the latest; it was reading the changelog from the wrong ref.

## 1.2.1 — 2026-10-22
- `check_update.py --apply` no longer refuses over untracked files in the engine clone; only tracked changes count as a dirty tree.

## 1.2.0 — 2026-10-22
- **Engine and workspace are separate.** This repository is now the engine only; data lives in a workspace made from the `council-workspace` template with the engine mounted as a git submodule pinned to a release. Why: a template copy could never pull upstream without merging the owner's benches, so no update could ever be offered. Now the engine is read-only for everyone but its maintainers and every workspace updates by moving one pointer.
- **Update check.** `scripts/check_update.py` compares the pinned engine to the latest tag, prints the release notes between, and supports `--apply` and a 3-day `--snooze` (`~/.claude/council/update-snooze`). The workspace `CLAUDE.md` runs it once per thread and offers Update now / Skip / Remind me in 3 days, mirroring NDLC.
- **Doctor** finds the workspace from the current directory, checks the submodule, diffs the workspace `CLAUDE.md` against the engine template, and reports an available or snoozed update.
- `templates/workspace/` holds the files a workspace is born with. Cloud routine prompts now fetch the submodule first.

## 1.1.0 — 2026-10-21
- **Depth profiles.** "Consult the council" at quick, standard or deep (`skills/convening`, `/council-consult`); quick writes a cited memo and no ledger; guest seats for one convening.
- **Materials gate and context folder.** Each bench declares what material each depth needs; every convening says cleared, downgraded or blind. `context/` is read first at every depth.
- **Dashboards on demand.** `--prior` on the builder computes what changed; the dashboard gets a Changes toggle, row marks and a link to the prior version; `build_effort_index.py` lists every round.
- **Standing watch.** `watch.md` per effort, a scheduled cloud routine (`orchestrator/watch.md`), triage against the ledger, log / queue / convene.
- **Show the math.** `calc` on derived evidence records.
- **Suite integration plan** for BDLC, NDLC and Total Recall (`docs/suite-integration.md`), written, not wired.

## 1.0.0 — 2026-10-20
First public release. Generalized from a private board-director's council for US healthcare services.
- Benches (one per hat), seats (one file each), efforts and rounds; round N opens by collecting answers to round N-1's requests.
- Persona library of 29 generic charters plus a template; seven presets.
- Engine: evidence ledger with tiers and the headline threshold, conflict register, rebuttal phase, evidence auditor, priority tiers, scoring against the bench's frame, assessment, principal-requests list, and the council-ledger dashboard.
- Commands: setup, bench, seat, run, round, status, doctor. Zero-install routing through CLAUDE.md; plugin manifest for marketplace install.
- Cloud orchestrator for unattended rounds delivered as pull requests.
