# Implementation worksheet: roblox-security-hardening

## Design review
- [ ] Treat every client payload as hostile, including numbers, strings, tables and Instances.
- [ ] Authorize from server state; reject nonfinite numbers, oversized or deep payloads and unknown keys before expensive work.
- [ ] Rate-limit by player and action; disconnect and clean limiter state on leave.
- [ ] Server computes all prices, damage, rewards and permissions; use idempotent durable transactions where needed.

## Build milestones
- [ ] Inventory all remotes, prompts and server entry points; classify mutation, permission and cost.
- [ ] Define schema with max lengths, depth, allowed keys, enum values and numeric ranges; validate runtime types despite strict annotations.
- [ ] Check server ownership, proximity, state and cooldown; consume a per-action token before expensive queries.
- [ ] Perform mutation without yielding across in-memory checks, or use explicit transaction/lock; reject duplicates with scoped idempotency keys.
- [ ] Log bounded reason codes and metrics, not raw secrets; test synthetic malicious payloads locally and hand behavioral checks to anti-cheat.

## Regression and failure triage
- [ ] Fuzz nil, wrong types, NaN, infinities, huge strings and unknown item IDs in an authorized local test.
- [ ] Test concurrent purchase/replay, unauthorized target, cooldown and rate exhaustion.
- [ ] Verify no mutation on rejection and no secret-bearing logs.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
