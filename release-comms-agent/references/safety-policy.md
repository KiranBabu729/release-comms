# Safety Policy

Two independent controls. They solve different problems and neither substitutes for the other.

- **Suppression** — deciding an item should not be communicated at all.
- **Redaction** — deciding that content within an item must not appear in the client-facing profile.

## 1. Suppression

Applies in full to the Resource Centre profile. Applies minimally to the internal email, where CSMs need the complete picture.

### Always suppressed from client-facing output

| Category | Reason |
|---|---|
| Security fixes | Announcing a specific vulnerability is a disclosure. Replace with a generic hardening line or omit. |
| Internal tooling / infrastructure | No client-observable change. |
| Spikes, chores, research tickets | No shipped change. |
| Reverted work | Was shipped and withdrawn. Announcing it is worse than silence. |
| Features behind an off or partial flag | Merged is not released. |
| Tickets whose fix version does not match the window | Timing error, not a policy call. |

### Security handling specifically

`Fixed SQL injection on login endpoint` must never reach a client-facing artifact. The rule:

- **Resource Centre profile:** omit, or fold into a single standing line such as *"routine security and performance improvements."*
- **Internal email:** include, marked **DO NOT RELAY**, with no technical detail beyond what a CSM needs to recognise the ticket if a client raises it.
- Never generate a `relay_snippet` for a security item. The field is nulled at the render boundary, not left to prompt discipline.

Implement as a rules file plus a classifier, and keep the rules file human-readable. A security policy nobody can read is a security policy nobody audits.

## 2. Redaction

Client-facing profile only. Deterministic scan first and authoritative; model verification second and additive.

### Banned in client-facing output

- Any client or account name other than the reader's own — cross-client leakage is the highest-severity failure in this system
- Internal service, repo, cluster and environment names
- Cause attribution and blame (*"caused by the payments team"*, *"a regression from the March refactor"*)
- Roadmap or timing hints not already publicly committed
- Competitor names appearing in ticket comments
- Personal data of any kind pulled from descriptions or logs
- Stack traces, error codes, internal ticket links

### Enforcement

```
deterministic_scan(item) -> findings[]        # authoritative
model_verify(item)       -> findings[]        # may add, may not clear
if findings: block render, route to human review
```

The model can never clear a deterministic finding. If it could, a persuasive-sounding justification would be enough to defeat the control.

## 3. Forwarding risk

The internal email contains client names by design. Someone will eventually forward it to a client.

Mitigations, in order of effectiveness:

1. **The `relay_snippet` column.** Give CSMs pre-written, approved text to copy, so there is no reason to forward the raw email. This is the actual control; the rest are supplements.
2. A clear header block marking the email internal.
3. Per-CSM sends rather than one broadcast — limits what any single forward exposes.
4. `DO NOT RELAY` markers on security rows.

## 4. Approval

No client-facing content is published by the system. Human review is a designed step, not a limitation:

- The reviewer sees suppressed items with reasons, low-confidence attributions, and any redaction findings.
- Approval requires an artifact link for anything ambiguous, not just an acknowledgement click.
- Every edit is logged and diffed against the draft.

Assume the approval step will be gamed under time pressure — a reviewer clearing a queue at speed is the realistic case, not the adversarial one. Design the review surface so the fastest path is also the correct one: default to showing only items that need a decision.
