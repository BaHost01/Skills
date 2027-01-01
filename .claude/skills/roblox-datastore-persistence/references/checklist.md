# Implementation worksheet: roblox-datastore-persistence

## Design review
- [ ] All durable writes are server-owned; never enable live API access just for tests.
- [ ] Use UpdateAsync for read-modify-write invariants; callbacks may retry and must not yield or cause external effects.
- [ ] Handle unknown write outcomes with idempotent operations and ordered per-key retries.
- [ ] Do not overwrite existing player data with defaults after a failed load.

## Build milestones
- [ ] Define schema version, defaults, migrations, key namespace and privacy/deletion requirements.
- [ ] Use an injected store adapter with isolated mocks; implement bounded load/save retries with jitter and request-budget checks.
- [ ] Acquire session lease with owner/token and expiry using atomic update; renew safely, reject stale owners and avoid blind lock stealing.
- [ ] Track dirty state and serialize writes per key; choose idempotency keys for uncertain outcomes; save periodically and on departure.
- [ ] On BindToClose, stop new mutations and perform bounded flush; preserve failures and never report a save without confirmation.

## Regression and failure triage
- [ ] Test migration from every supported schema, failed load, duplicate request and uncertain write.
- [ ] Simulate competing sessions and expired lease; assert stale session cannot commit.
- [ ] Test shutdown and request throttling with mocks; do not use live player records.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
