# Council intake form (paste-in version)

Use this where the click-through screens in `skills/intake` are not available: a cloud session, claude.ai chat, another agent, or a principal who prefers to fill it in at once. Send the block below as one message. The principal fills in what they know and leaves the rest blank; every blank becomes an "assumed" line on the confirmation card. Parse the reply into the same `brief.md` the screens produce, then show the confirmation card.

```
COUNCIL INTAKE FORM
Fill in what you know. Leave anything else blank; the council shows what it assumed before it runs.

1. WHAT WE'RE REVIEWING
Review type: [ ] New venture  [ ] PE / investment / M&A  [ ] Due diligence  [ ] Marketing or GTM plan  [ ] Internal initiative  [ ] Decision  [ ] Research question  [ ] Other: ___
Effort name:
What exactly should the council assess (1-2 sentences):
Who will read the output:
Your role:

2. BENCHMARK (who we compare against)
Industry / sector:
Sub-sector or niche:
Business model:
Stage / size (revenue, employees):
Geography:
Ownership / funding (bootstrapped, VC, PE, family, public):
3-5 comparable companies, funds or deals (optional):

3. SUCCESS
What success looks like, specifically:
Time frame:
Hard numbers it must clear (margin, growth, IRR, budget):

4. THE CASE AND THE CONCERNS
The pitch, as its biggest fan would say it:
What you believe is true that we should test:
What worries you most:
Must-cover or off-limits (competitor, regulator, perspective):

5. MATERIALS
Folders to read (Drive, Notion, SharePoint, local path):
Specific files:
Anything to ignore:
Files coming later:
Confidential to this effort only?  [ ] Yes  [ ] No

6. RUN SETTINGS
Depth:  [ ] Quick  [ ] Standard  [ ] Deep
Deadline:
Output:  [ ] Dashboard + memo  [ ] IC / board deck  [ ] One-pager
Keep watching between rounds?  [ ] No  [ ] Yes, how often: ___
```

The budget ceiling is not on the form: run planning (`skills/run-planning`) sets it right after intake, with the estimate in front of the principal.
