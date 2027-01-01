---
name: roblox-security-hardening
description: "Audit server trust boundaries, remote schemas, authorization, abuse limits and economy invariants; not movement detection."
---
# roblox-security-hardening

## Mission & Trigger Boundaries
Audit server trust boundaries, remote schemas, authorization, abuse limits and economy invariants; not movement detection.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Treat every client payload as hostile, including numbers, strings, tables and Instances.
- Authorize from server state; reject nonfinite numbers, oversized or deep payloads and unknown keys before expensive work.
- Rate-limit by player and action; disconnect and clean limiter state on leave.
- Server computes all prices, damage, rewards and permissions; use idempotent durable transactions where needed.

## Step-by-Step Workflow
1. Inventory all remotes, prompts and server entry points; classify mutation, permission and cost.

2. Define schema with max lengths, depth, allowed keys, enum values and numeric ranges; validate runtime types despite strict annotations.

3. Check server ownership, proximity, state and cooldown; consume a per-action token before expensive queries.

4. Perform mutation without yielding across in-memory checks, or use explicit transaction/lock; reject duplicates with scoped idempotency keys.

5. Log bounded reason codes and metrics, not raw secrets; test synthetic malicious payloads locally and hand behavioral checks to anti-cheat.

## Good vs. Bad Patterns
Bad: `remote.OnServerEvent` accepts a client-supplied price. Good: accept item ID only, resolve price from server catalog and atomically verify/spend balance. Numeric guard: `type(x) == "number" and x == x and math.abs(x) < math.huge` before range checking.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Fuzz nil, wrong types, NaN, infinities, huge strings and unknown item IDs in an authorized local test.
- Test concurrent purchase/replay, unauthorized target, cooldown and rate exhaustion.
- Verify no mutation on rejection and no secret-bearing logs.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
