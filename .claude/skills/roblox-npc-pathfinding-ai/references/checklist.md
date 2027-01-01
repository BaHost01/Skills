# Implementation worksheet: roblox-npc-pathfinding-ai

## Design review
- [ ] Server owns consequential NPC state and rewards; avoid client-controlled NPC authority.
- [ ] Bound path computations and expensive perception per tick; stagger updates by relevance.
- [ ] Cancel stale paths and connections when state changes or NPC despawns.
- [ ] Do not treat a successful path computation as proof the NPC reached its goal.

## Build milestones
- [ ] Define states such as Idle, Patrol, Chase, Attack, Return and Disabled; explicit enter/exit and transition criteria.
- [ ] Configure agent size and path costs from actual rig and level; use server perception and line-of-sight checks.
- [ ] Compute paths with protected calls; track generation IDs and discard stale results after target change.
- [ ] Handle blocked forward waypoints, timeout/stuck, moving targets and unreachable goals with bounded repath/backoff.
- [ ] Budget near/far tick frequency and max concurrent computations; destroy listeners and ownership state on despawn.

## Regression and failure triage
- [ ] Test closed door, blocked path, disappearing target, despawn and unreachable destination.
- [ ] Stress representative NPC count and report p95 tick duration and path queue length.
- [ ] Check ownership and server-observed combat outcomes with two clients.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
