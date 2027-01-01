---
name: roblox-testing-and-qa-harness
description: "Create deterministic tests, regression fixtures, CI gates and multiplayer/device acceptance evidence; not production feature implementation."
---
# roblox-testing-and-qa-harness

## Mission & Trigger Boundaries
Create deterministic tests, regression fixtures, CI gates and multiplayer/device acceptance evidence; not production feature implementation.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Test local authorized fixtures only; never touch third-party games or live player data.
- Distinguish unit, integration, Studio, device and production tests; no invented success.
- Mock nondeterministic clocks/services and explicitly test failure paths.
- Tests assert behavior, not only lack of exceptions.

## Step-by-Step Workflow
1. Map user flows, invariants and failure modes to a test matrix with owner, fixture and expected result.

2. Extract pure Luau modules and inject store, clock, RNG and remote adapters; create deterministic fixtures.

3. Add local invalid-input, rate, replay and concurrency tests for server boundaries; verify rejected requests do not mutate state.

4. Run static formatting/lint/typecheck in actual project; test two-client server, respawn, reconnect, device and streaming conditions when available.

5. Record evidence and regressions; require repeatable reproduction and targeted regression before marking a defect fixed.

## Good vs. Bad Patterns
Bad: one solo playtest with no assertions. Good: unit fixtures for state, mock store failures, two-client server test for authority, mobile input run and profiler evidence with explicit statuses.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Run test suite with known seed and record command, exit code and environment.
- Ensure at least one negative test per server mutation and one teardown test per controller.
- Mark any missing runtime or device test BLOCKED/NOT RUN and list required setup.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
