---
name: roblox-datastore-persistence
description: "Design durable player data, migrations, session locking, retries and shutdown; not purchase product design."
---
# roblox-datastore-persistence

## Mission & Trigger Boundaries
Design durable player data, migrations, session locking, retries and shutdown; not purchase product design.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- All durable writes are server-owned; never enable live API access just for tests.
- Use UpdateAsync for read-modify-write invariants; callbacks may retry and must not yield or cause external effects.
- Handle unknown write outcomes with idempotent operations and ordered per-key retries.
- Do not overwrite existing player data with defaults after a failed load.

## Step-by-Step Workflow
1. Define schema version, defaults, migrations, key namespace and privacy/deletion requirements.

2. Use an injected store adapter with isolated mocks; implement bounded load/save retries with jitter and request-budget checks.

3. Acquire session lease with owner/token and expiry using atomic update; renew safely, reject stale owners and avoid blind lock stealing.

4. Track dirty state and serialize writes per key; choose idempotency keys for uncertain outcomes; save periodically and on departure.

5. On BindToClose, stop new mutations and perform bounded flush; preserve failures and never report a save without confirmation.

## Good vs. Bad Patterns
Bad: overwrite data after a GetAsync error. Good: fail closed into a recoverable loading/error state, preserve original data and retry within budget. Pure migration functions are tested against saved fixtures.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Test migration from every supported schema, failed load, duplicate request and uncertain write.
- Simulate competing sessions and expired lease; assert stale session cannot commit.
- Test shutdown and request throttling with mocks; do not use live player records.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
