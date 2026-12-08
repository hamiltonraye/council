# Council intake form (paste-in version)

Use this where the click-through screens in `skills/intake` are not available: a cloud session, claude.ai chat, another agent, or a principal who prefers to fill it in at once. Before sending it, prefill every line the conversation and the files already answer, and mark the best guess on each checkbox line with "(recommended)". Send the block below as one message. The principal ticks, edits or leaves blank; every blank becomes an "assumed" line on the confirmation card. Parse the reply into the same `brief.md` the screens produce, say back the path card, then show the confirmation card.

```
COUNCIL INTAKE FORM
Tick what fits, fix anything prefilled, leave the rest blank. The council shows what it assumed before it runs.
"Not sure" is always a fine answer: the council estimates it and asks you to confirm later.

1. YOUR GOAL
What are you trying to solve for?  [ ] Go / no-go call  [ ] Choose between options  [ ] Set a price, terms or structure  [ ] Launch or grow something  [ ] Understand a question  [ ] Other: ___
What happens with the answer?  [ ] I commit money or time  [ ] I present it to a board, IC or client  [ ] I change our plan  [ ] I just need to understand it
Who reads the output?  [ ] Just me  [ ] My team  [ ] A board, IC or investors  [ ] A client or partner
Ready by (date, or blank):
Effort name:

2. MATERIALS
Folders or files to read (Drive, Notion, SharePoint, local path):
Things that exist but aren't in those files yet (actuals, pricing history, client list, signed LOI ...):
Read our accounting data, read-only, for this effort?  [ ] Yes  [ ] Not this round
Anything to ignore:
Confidential to this effort only?  [ ] Yes (recommended)  [ ] No

3. THE DECISION
Exactly what should the council help you decide (one sentence):
Options on the table (one per line):
Is the question settled?  [ ] Settled, assess it as framed  [ ] Still forming, suggest sharper framings

4. WHO WE COMPARE AGAINST
Compare against (one sentence: sub-sector, size, model, ownership, place, period):
  e.g. "Founder-led US design studios, $1-5M revenue" or "PE-backed US dental platform add-ons, $5-50M revenue, 2015-2025"
  Narrower is more relevant; the council widens only if fewer than 30 comparable cases have published results, and says so.
Named companies, deals or firms to compare against (optional):  [ ] Suggest 5 for me to confirm  [ ] Council chooses

5. SUCCESS
What success looks like, specifically:
Time frame:  [ ] 6 months  [ ] 12 months  [ ] 18-24 months  [ ] 3-5 years
Hard numbers it must clear (margin, growth, IRR, budget):
Deals only, how returns are measured (hold period, exit multiple, distribute or hold cash):

6. YOUR NUMBERS
Use your numbers as the base case?  [ ] Yes, show the council's beside them (recommended)  [ ] Test them, council's numbers lead  [ ] Mine only
The numbers that matter here, with what each includes and where it comes from:
  e.g. value of a day of your time / cost per unit and what it includes / list or audience size / how the price was set / governing document / base-case EBITDA

7. WHO DECIDES, AND THE CASE
Who has to say yes (buyers, board, partner, regulator, team):
Buyers or groups to test this with:
The strongest case for it, as its biggest fan would say it:
What you believe is true that the council should test:
What worries you most:
Must-cover or off-limits (competitor, regulator, perspective):

8. OUTPUT
Depth:  [ ] Quick memo  [ ] Standard round  [ ] Deep round
Format:  [ ] Dashboard + assessment  [ ] IC / board deck  [ ] One-pager  [ ] Brief for a client or partner
Detail:  [ ] Decision summary first, detail in the appendix (recommended)  [ ] Full working detail
House template for the deck (file or link, or blank):
Keep watching between rounds?  [ ] No  [ ] Weekly  [ ] Monthly
```

The budget ceiling, seats and models are not on the form: run planning (`skills/run-planning`) sets them right after intake, with the estimate in front of the principal.

## Round 2 and later (paste-in)
```
COUNCIL ROUND <N> INTAKE
Last round: <the decision> · compared to: <peer group> · outlook <score> ±<band>
Still the question?  [ ] Same (recommended)  [ ] Sharpen to: "<variant>"  [ ] Changed to: ___
Answers (fill any you can; "not sure" is fine):
  1. <plain-words request> [J-012]:  [ ] <option A>  [ ] <option B>  [ ] Not sure
  2. <plain-words request> [G-004]:
What prompted this round?  [ ] New documents  [ ] Something changed  [ ] A deadline  [ ] Refresh
New files:
Re-run:  [ ] Only what changed (recommended)  [ ] Everything
Same peer group?  [ ] Yes (recommended)  [ ] Change to: ___
```
