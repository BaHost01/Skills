# Implementation worksheet: roblox-testing-and-qa-harness

## Design review
- [ ] Test local authorized fixtures only; never touch third-party games or live player data.
- [ ] Distinguish unit, integration, Studio, device and production tests; no invented success.
- [ ] Mock nondeterministic clocks/services and explicitly test failure paths.
- [ ] Tests assert behavior, not only lack of exceptions.

## Build milestones
- [ ] Map user flows, invariants and failure modes to a test matrix with owner, fixture and expected result.
- [ ] Extract pure Luau modules and inject store, clock, RNG and remote adapters; create deterministic fixtures.
- [ ] Add local invalid-input, rate, replay and concurrency tests for server boundaries; verify rejected requests do not mutate state.
- [ ] Run static formatting/lint/typecheck in actual project; test two-client server, respawn, reconnect, device and streaming conditions when available.
- [ ] Record evidence and regressions; require repeatable reproduction and targeted regression before marking a defect fixed.

## Regression and failure triage
- [ ] Run test suite with known seed and record command, exit code and environment.
- [ ] Ensure at least one negative test per server mutation and one teardown test per controller.
- [ ] Mark any missing runtime or device test BLOCKED/NOT RUN and list required setup.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
