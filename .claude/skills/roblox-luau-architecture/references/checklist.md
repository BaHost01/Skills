# Implementation worksheet: roblox-luau-architecture

## Design review
- [ ] Use --!strict on new first-party modules; public types are explicit, not blanket any.
- [ ] Server authority and secrets stay in server-only containers; shared types are not shared authority.
- [ ] Lifecycle has a single owner and idempotent teardown; do not require modules in a cycle.
- [ ] Parallel Luau only after profiling; check API thread-safety, require before desynchronizing and synchronize unsafe mutations.

## Build milestones
- [ ] Map services to src/server, src/client and src/shared; verify existing Rojo project mapping rather than imposing a new layout.
- [ ] Define exported types, dependency interfaces and Init/Start/Destroy lifecycle; topologically order initialization.
- [ ] Separate pure computations from Instance effects and network handlers; inject clocks and stores for tests.
- [ ] Use bounded task scheduling; track delayed threads, connections and temporary instances; stop them during destruction.
- [ ] Profile hot paths before buffers or Actors; partition independent jobs and publish results in serial.

## Regression and failure triage
- [ ] Run project-aware Luau type checking, lint and format.
- [ ] Build Rojo mapping if present; check service visibility and require graph.
- [ ] Create/destroy repeatedly; verify connections and tasks settle; compare profiler captures for parallel changes.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
