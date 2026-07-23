# Tone and Style Reference

Patterns observed across a corpus of approved in-app guides. Each rule is paired with the reason it
exists, because a rule you understand survives a long generation and a rule you memorized does not.

## Guide titles

Short, functional noun-phrases. Users scan a guide list; they are matching a title against a task
they already have in mind, not reading for pleasure.

| Good | Avoid |
|---|---|
| Accessing Board Materials | How to Access Your Board Materials |
| Create Meeting Book | Getting Started With Meeting Books |
| Install Edit and Link | The Complete Edit and Link Setup Walkthrough |

## Voice

Second person, present tense, encouraging, minimal jargon. In-app guidance appears over a live UI
while the user is mid-task; anything that reads like documentation breaks the flow.

- Write "Click Dashboard," not "The user should click on the Dashboard tab."
- Write "You'll see your saved agendas here," not "Saved agendas will be displayed."

## Step body text

One to two sentences, opening with an imperative verb. If a step needs three sentences, it is
probably two steps.

## Explanatory follow-up

After a `Click X` instruction, add one short sentence describing what the user now sees or gains.
This closes the loop — the user can confirm they are in the right place before continuing, which is
the single biggest driver of guide completion rates.

Example: "Click **Save**. Your agenda is now linked to the meeting and visible to all invitees."

## Notes and callouts

Use a `Note:` prefix on its own line, reserved for:

- License or entitlement requirements
- Permission or admin-role restrictions
- Dependencies on another feature being enabled first

Reserving `Note:` for exactly these three categories keeps it meaningful. Once it starts carrying
general commentary, users stop reading it, and the licensing warning is the one they most needed.

## CTA labels

Plain, capitalized, action-oriented: `NEXT`, `GUIDE ME`, `WATCH VIDEO`, `Back`. Consistency across
guides means the user learns the vocabulary once.

## Screenshots and embedded media

Every step gets an image or GIF directly under the step text showing the exact UI state. No
purely text-only steps. Drafts use a placeholder in the form:

```
[SCREENSHOT: Multi-day configuration panel with the Add Day button highlighted]
```

Describe what the image must show, not just that an image goes here — the person capturing it is
usually not the person who wrote the step.

## Closing

A simple wrap-up confirming the action is complete. No heavy sign-off language, no "Congratulations!
You have successfully completed..." The user finished a task; they want to get back to work.
