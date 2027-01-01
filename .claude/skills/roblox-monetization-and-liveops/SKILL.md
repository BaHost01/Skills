---
name: roblox-monetization-and-liveops
description: "Implement developer-product receipts, entitlements and cross-server live events; not generic durable storage."
---
# roblox-monetization-and-liveops

## Mission & Trigger Boundaries
Implement developer-product receipts, entitlements and cross-server live events; not generic durable storage.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Never grant paid goods from a client signal or purchase-finished UI event.
- ProcessReceipt is server-owned; durable grant and receipt identity must be atomic for the relevant record.
- Do not acknowledge a receipt until durable grant is confirmed or known already granted.
- Verify product policy, eligibility, pricing and platform rules; do not make actual purchases in tests.

## Step-by-Step Workflow
1. Inventory products and entitlements, server-owned catalog, product ID mapping and user-visible disclosures.

2. Implement one ProcessReceipt dispatcher; validate known product/player identity and handle absent player or store outage by deferring.

3. Apply grant and purchase ID together using idempotent persistence; return granted only after confirmed commit; preserve duplicate history appropriately.

4. Cache game-pass entitlement with appropriate refresh after verified purchase; handle service failures without granting unverified entitlements.

5. Version live event configs, enforce server-time windows and policy; use MemoryStore for transient coordination and MessagingService for notifications, not durable truth.

## Good vs. Bad Patterns
Bad: grant currency on PromptProductPurchaseFinished or acknowledge before save. Good: receipt processor atomically stores reward and purchase ID; retry returns already-granted without duplicating reward.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Test duplicate and concurrent receipt delivery, disconnect, unknown product and storage failure in mocks.
- Test entitlement refresh and live event config rollback; verify server clock boundaries.
- Verify policy and UI disclosures; do not transact with real Robux during tests.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
