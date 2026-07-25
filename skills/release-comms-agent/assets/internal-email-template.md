**Subject:** Release 2026-W30 — 3 fixes across your accounts

> **INTERNAL ONLY — do not forward.**
> Use the **Relay text** column when contacting clients. It is pre-approved and safe to send verbatim.

Recipient: Priya Raman (CSM) · Accounts: Northwind Logistics, Vantage Health

---

## Summary

Three client-reported defects were fixed this week, two of them across your accounts. Scheduled report delivery ships to Professional and above — expect questions from Starter accounts asking why they cannot see it. One item is withheld from client communication.

## What's new

**Scheduled report delivery** — Reports can now be sent automatically to a list of recipients on a daily, weekly, or monthly schedule. *Available on Professional and above.*

**Faster account listings** — Account listings now load in pages, improving load times for larger datasets. Existing integrations are unaffected.

## Client-reported fixes

| Client | Reporter | Ticket | Severity | Relay text | Confidence |
|---|---|---|---|---|---|
| Northwind Logistics | J. Alvarez | PLAT-4412 | High | Resolved an issue where some invoices intermittently failed to generate. Affected invoices now generate on the normal schedule. | high |
| Vantage Health | S. Kaur | PLAT-4431 | Medium | Dashboard timestamps now follow the timezone set in Account Settings rather than defaulting to UTC. | high |

## Needs attribution

| Ticket | What we know | Missing |
|---|---|---|
| API-2209 | Reporter domain `contractor.example` — shared domain, cannot resolve to one account | Client account. Raised by an internal QA engineer; original requester not recorded on the ticket. |

*Confirm the account and update the client field on the ticket so this resolves automatically next week.*

## Withheld from client communication

| Ticket | Category | Reason |
|---|---|---|
| SEC-1180 | Security | **DO NOT RELAY.** Folded into the standing hardening line in the client note. |
| PLAT-4402 | Reverted | Shipped and withdrawn mid-week. Not announced. |
| MOB-880 | Feature flag at 10% | Not fully released. Held for a future note. |

---

*Release 2026-W30 · ref a1b2c3d4 · [Approved Resource Centre draft](#)*
