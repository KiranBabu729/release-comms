# Formatting Examples

The two failure modes below account for most rejected drafts. Both appear late in long outputs,
after the model has produced several correct steps and begins compressing.

## Failure 1 — collapsed lines and bulleted instruction body

**Incorrect:**

```
Step 2: Enable Multi-Day Meeting Option
Action: Configure meeting days Instruction:
- Click Add Day
- Set the start time
- Set the end time
```

Two things went wrong. `Instruction:` was pulled onto the `Action:` line, and the instruction body
became a bullet list. Pendo renders the body as a single tooltip paragraph, so bullets either break
the layout or read as a checklist the user is supposed to tick off.

**Correct:**

```
Step 2: Enable Multi-Day Meeting Option
Action: Configure meeting days
Instruction: Click Add Day to create additional meeting days, then set the start and end time for
each; the first agenda item on each day will use the start time you configure here.

[SCREENSHOT: Multi-day configuration panel with the Add Day button highlighted]
```

`Action:` and `Instruction:` each sit on their own line, and the three separate actions are combined
into one flowing sentence.

## Failure 2 — inventing behavior to fill a gap

When the ticket says a panel exists but not what the confirmation state looks like, the temptation
is to write a plausible sentence. Don't. Write the step for what is documented and move the gap to
the end:

```
## Open Questions / Assumptions

- The ticket does not describe the confirmation state after saving a multi-day agenda. Step 4
  currently ends at the save action; confirm whether a toast or a redirect follows.
```

A flagged gap costs one clarifying message. An invented step ships to customers and gets discovered
by them.

## Failure 3 — a step that is really two steps

**Incorrect:**

```
Instruction: Navigate to Settings, select the Integrations tab, find your provider in the list,
click Connect, and complete the OAuth prompt in the popup window.
```

That is a full workflow inside one tooltip. Split it at the point where the UI context changes —
here, when the OAuth popup opens.
