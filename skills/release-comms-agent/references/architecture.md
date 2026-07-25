# Architecture

## 1. Canonical object

Everything renders from one object. There is no path where the email and the Resource Centre draft are generated independently — that is how two artifacts describing the same fix end up contradicting each other.

```
Release
├── release_id            e.g. "2026-W30"
├── window_start / window_end
├── environment           production | staging
├── generated_at
├── content_hash          stamped into every rendered artifact
└── items[]  ReleaseItem
```

```
ReleaseItem
├── ticket_key            JIRA-1234
├── raw_summary           engineer-written
├── raw_description
├── category              new_feature | enhancement | bug_fix | security | internal | reverted | unknown
├── audience_visibility   public | internal_only | suppressed
├── suppression_reason    null unless suppressed
├── flag_state            off | partial | on | not_flagged
├── entitlement           all | tier_x | beta_cohort | named_accounts
├── client_refs[]         { client_id, client_name, reporter_name, reporter_email,
│                           source, confidence, csm_owner }
├── client_title          client-voice title
├── client_body           client-voice paragraph
├── relay_snippet         one sentence, CSM-relayable verbatim
├── media[]               { type, url, alt_text, source }  — optional
└── review_state          draft | edited | approved
```

Full contract: `../assets/release.schema.json`

## 2. Stages

### 2.1 Adapter
Pulls issues resolved within the release window. Field access is entirely indirect — the adapter reads a YAML map, never hardcoded `customfield_10042`. Adapter interface is defined so a second tool (Linear) can be stubbed to prove the abstraction holds.

**Output:** raw issue records.

### 2.2 Normalize
Flatten Jira's response into a stable internal shape. Strip Jira markup. Resolve linked issues, epics, components. Attach comment threads (needed for attribution, discarded before render).

**Failure mode:** description fields containing pasted logs, stack traces, or customer emails. Truncate and mark, do not pass raw into any prompt that renders output.

### 2.3 Classify
Deterministic first, model second.

- Deterministic: issue type, labels, project key, resolution value, security-level field → category, where the config gives an unambiguous mapping.
- Model: only for records the rules leave as `unknown`, using `stage-prompts.md`.

Any model-assigned category carries a confidence and is listed in the review UI.

### 2.4 Suppress
Rule-driven exclusion. See `safety-policy.md`. Suppressed items are retained in the object with a reason — never deleted. The reviewer must be able to see what was withheld and why, otherwise the suppression layer is unauditable.

### 2.5 Attribute
The core value stage. Resolves `client_refs` via a **priority chain**, stopping at first hit:

| Priority | Source | Confidence |
|---|---|---|
| 1 | Dedicated client custom field | high |
| 2 | Linked support ticket (Zendesk / Salesforce / HubSpot) | high |
| 3 | Account label matching a known account key | medium |
| 4 | Reporter email domain matched against account domain table | medium |
| 5 | Client name detected in description or comments | low |
| — | No hit | `UNKNOWN` |

Rules:
- `low` and `UNKNOWN` rows render into a **Needs attribution** block, not the main table.
- A ticket may have multiple `client_refs`. All are listed.
- CSM owner is joined from the account table, not inferred.
- The model is used only for step 5, and only to *extract candidate names*, never to decide the mapping.

**Failure mode this prevents:** telling Client A that their bug is fixed when it was Client B's bug. This is the single incident that gets the tool banned.

### 2.6 Translate
Engineer-voice → client-voice. Model-driven, tightly constrained: controlled vocabulary, banned-phrase list, maximum reading grade, no cause attribution, no internal service names. See `stage-prompts.md`.

Produces `client_title`, `client_body`, `relay_snippet` in a single pass so all three stay consistent.

### 2.7 Redact
Applies only to the client-facing profile. Deterministic banned-term scan plus cross-client name detection, then a model-based verification pass (`stage-prompts.md`) as a second opinion. A hit blocks render and routes the item to review.

Order matters: deterministic scan runs first and is authoritative. The model can add findings; it cannot clear them.

### 2.8 Render — two profiles

| | Internal email | Resource Centre draft |
|---|---|---|
| Audience | CSM / AD | Clients, after human paste |
| Client names | Required | Never |
| Internal service names, jargon | Permitted | Stripped |
| Security fixes | Included, flagged *do not relay* | Generic hardening line or omitted |
| Tone translation | Light | Full |
| Redaction pass | Skipped | Mandatory |
| Suppression | Minimal — internal teams want the full picture | Full ruleset |
| Formats | HTML, DOCX, PDF | Paste-safe HTML, Markdown |

The profile boundary is where policy is enforced. Nothing downstream re-checks it, and nothing upstream needs to know about it.

## 3. Sequencing

Generate the **Resource Centre draft first**, have the human validate it, then build the internal email referencing the approved `relay_snippet` values.

Reversed, the two artifacts describe the same fix differently. CSMs notice, and trust in the tool erodes faster than any accuracy problem would cause.

## 4. Paste fidelity

The Resource Centre draft is a paste target, not a document. Rich text pasted out of Word carries junk markup; text pasted out of a rendered PDF loses structure.

- Emit constrained HTML: `p`, `h3`, `ul`, `li`, `strong`, `em`, `a` only. No classes, no inline styles, no `div`, no tables.
- Provide Markdown as a fallback.
- Keep DOCX and PDF export for the **review and sign-off copy**, which is a different artifact from the paste source. Separate them in the UI so nobody pastes from the wrong one.

Verify your Resource Centre editor's accepted markup subset before finalising the tag allowlist — it takes one test paste.

## 5. Reconciliation

Once a human pastes, the system no longer knows what was published, and drafts get edited during validation.

Stamp `release_id` and `content_hash` into a footer line or HTML comment on every artifact. This gives you:
- an answer to "what did we actually tell clients on 12 June?"
- the diff needed to compute **human edit distance**, the best available tuning signal.

## 6. Human approval

Draft → review → diff → publish. No auto-send, ever, in either profile. Log every human edit; the accumulating edit corpus is both a prompt-tuning input and a quality metric.

## 7. Known limitations

- Attribution quality is capped by Jira hygiene. A team that does not record the reporting client will get a mostly-empty table, and the tool cannot fix that.
- Merged is not released. If feature flags are not represented in Jira, `flag_state` degrades to `not_flagged` and premature announcements become possible.
- Entitlement data usually lives outside Jira. Without it, tier-gated features get announced to accounts that cannot buy them.
- The tool can manufacture false confidence. A reviewer approving quickly to clear a queue is worse than an honest `UNKNOWN`.
