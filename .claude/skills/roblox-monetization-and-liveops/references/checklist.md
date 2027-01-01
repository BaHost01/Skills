# Implementation worksheet: roblox-monetization-and-liveops

## Design review
- [ ] Never grant paid goods from a client signal or purchase-finished UI event.
- [ ] ProcessReceipt is server-owned; durable grant and receipt identity must be atomic for the relevant record.
- [ ] Do not acknowledge a receipt until durable grant is confirmed or known already granted.
- [ ] Verify product policy, eligibility, pricing and platform rules; do not make actual purchases in tests.

## Build milestones
- [ ] Inventory products and entitlements, server-owned catalog, product ID mapping and user-visible disclosures.
- [ ] Implement one ProcessReceipt dispatcher; validate known product/player identity and handle absent player or store outage by deferring.
- [ ] Apply grant and purchase ID together using idempotent persistence; return granted only after confirmed commit; preserve duplicate history appropriately.
- [ ] Cache game-pass entitlement with appropriate refresh after verified purchase; handle service failures without granting unverified entitlements.
- [ ] Version live event configs, enforce server-time windows and policy; use MemoryStore for transient coordination and MessagingService for notifications, not durable truth.

## Regression and failure triage
- [ ] Test duplicate and concurrent receipt delivery, disconnect, unknown product and storage failure in mocks.
- [ ] Test entitlement refresh and live event config rollback; verify server clock boundaries.
- [ ] Verify policy and UI disclosures; do not transact with real Robux during tests.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
