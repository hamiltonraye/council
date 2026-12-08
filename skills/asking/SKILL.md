---
name: asking
description: "How the council asks the principal anything: short click-through screens in chat with AskUserQuestion, typing kept to the few things that cannot be offered as choices, a confirmation card before anything is written, and a paste-in fallback where buttons are unavailable. Every interactive moment in the engine follows it: setup, bench design, seats, intake, run planning, the watch, the doctor, consults, the round close and the chair's pivot questions."
---

# asking

The principal should be clicking, not reading. Every time the council needs something from the person in front of it, it asks in screens of clickable choices, not in a wall of numbered questions.

## The screen
One screen is one `AskUserQuestion` call:
- one to four questions, each with two to four options;
- a header of twelve characters or fewer per question ("Goal", "Ceiling", "Cadence");
- each option a short label (one to five words) with a one-line description of what choosing it does;
- `multiSelect: true` only where several answers can be true at once (outputs, folders, seats, things to cover);
- the tool adds an "Other" box to every question, so free text is always one click away. Never add an "Other" option yourself.

## Rules
1. **Prefill, then ask.** Read the conversation, `council.md`, the bench and the effort folder first. Never ask what is already answered. Where there is a good guess, make it the first option and append "(Recommended)".
2. **Offer, don't ask to type.** If the answer is one of a known set (presets, personas, models, cadences, folders found, seats on the bench), list them as options. Search for candidates first (files, folders, connected drives, prior answers) so the principal picks.
3. **Type only what cannot be offered.** Names, a one-sentence description, the pitch. Where a candidate can be drafted from context, offer it as a clickable option ("Use this: ...") with Other for the principal's own words. What is left goes in one short message of numbered one-line blanks, at most five, any of which may be left blank.
4. **Small screens, few of them.** Split into screens of at most four questions. Say up front, in one line, how many screens there are ("Four quick screens, mostly clicks").
5. **Skip ahead.** If an "Other" answer covers a later question, skip it.
6. **Confirm before writing.** End every multi-screen flow with a card of at most fifteen lines (everything answered, everything assumed marked "assumed"), then one screen: **Looks right (Recommended)** / **Change something** / **Cancel** or **Save for later**. "Change something" offers the card's lines as a multiSelect and re-asks only those.
7. **Decisions are buttons.** Any yes/no or pick-one moment (Go, Update now, Swap now, Promote, Delete) is an `AskUserQuestion` screen, never "reply yes to continue". Destructive choices are never the Recommended option.
8. **Plain words.** Write every question the way a colleague would ask it. No engine vocabulary on a screen (ledger, T1, seat, reference class, request IDs); say what each option means or costs in its description, including the trade-off ("Narrower: more relevant, fewer data points").
9. **"Not sure" is always an answer.** Any question asking for a number or a fact the principal may not know carries a **Not sure, council estimates** option. Choosing it records an assumption on the card and a request to confirm it later; it never blocks the flow.
10. **Lead, don't wait.** Where the principal may not know what the council needs, ask the goal first, read what they have, say back the path, then ask only what is left (`skills/intake`).
11. **Show, don't recite.** Results after a screen (a roster, a plan, a watch) are a compact table or card, not paragraphs.

## Where there are no buttons
In a cloud round nobody is asked anything: questions become `QUESTION.md` and requests per `agents/chair.md`. In claude.ai chat, another agent, or any session without `AskUserQuestion`, send the same questions as one message laid out as a form: one line per question, options as `[ ]` checkboxes, blanks as `Field:` lines, the Recommended option marked. Parse the reply into the same output and show the same confirmation card. `skills/intake/references/intake-form.md` is the worked example.

## Never
- More than four questions on one screen, or more than four options per question.
- A question whose answer is already in the conversation or the files.
- "Reply with 1, 2 or 3" where a button would do.
- Writing a bench, a seat, a brief or a plan before the confirmation card is accepted.
