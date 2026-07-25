# Configuration

The agent contains no hardcoded Jira field IDs. Portability comes from this layer, not from the number of connectors.

## Files

| File | Purpose |
|---|---|
| `config/jira-mapping.yaml` | Which fields, types, statuses and projects mean what |
| `config/suppression-rules.yaml` | What never reaches clients |
| `config/vocabulary.yaml` | Controlled terms, banned phrases, reading grade |
| `config/accounts.yaml` | Account key, name, domains, CSM owner, tier |

Examples of each are in `../assets/` with `.example.yaml` suffixes. Copy, strip the suffix, edit.

## Onboarding a new Jira instance

1. **Find your custom field IDs.** `GET /rest/api/3/field` returns every field with its `customfield_NNNNN` id. Search the response for your client/account field.
2. **Decide what "shipped" means.** Usually a resolution value plus a status, sometimes a fix version. Ambiguity here is the most common cause of items appearing a week late or twice.
3. **List the project keys in scope.** Internal tooling projects almost always need excluding wholesale.
4. **Populate the account table.** Account key, display name, email domains, CSM owner, tier. This table is what makes attribution and per-CSM routing work; without it the project is just another release-note generator.
5. **Dry run against one past week.** Compare the output to what was actually communicated. Log every discrepancy as a mapping fix, not a prompt fix — most first-week errors are configuration, not the model.

## Field resolution precedence

Where more than one source could supply a value, the adapter uses the first that resolves:

```
client        : custom_field -> linked_support_ticket -> label -> reporter_domain -> text_extraction
category      : issue_type -> label -> resolution -> model_classification
release_window: fix_version -> resolved_date range
csm_owner     : accounts.yaml join on client_id   (never inferred)
```

`csm_owner` is deliberately join-only. An inferred account owner routes a client's information to the wrong person.

## Multi-tool support

The adapter interface is:

```
fetch_release_items(window_start, window_end, config) -> RawIssue[]
```

`RawIssue` is tool-agnostic. Implementing a second adapter means satisfying that signature and supplying a mapping file — the rest of the pipeline is unchanged. A Linear stub exists to prove the abstraction; it is not a supported integration.

## Configuration validation

Run the config validator before every release cycle, not just at setup. It should fail loudly on:

- a mapped custom field that no longer exists (Jira admins rename and delete fields without warning)
- an account in `accounts.yaml` with no CSM owner
- a domain claimed by two accounts
- a suppression rule that matches nothing across the last 90 days — usually a dead rule that gives false assurance

That last check matters. A suppression rule that silently stopped matching is indistinguishable from one that is working.
