# Implementation worksheet: roblox-combat-and-hitboxes

## Design review
- [ ] Client sends attack intent, not damage, target authority or cooldown completion.
- [ ] Server owns state machine and damage; attack IDs deduplicate hits per intended hit window.
- [ ] Use swept server queries with explicit filters; account for initial overlap and streaming limitations.
- [ ] Lag compensation is bounded and based on server-observed history, never unlimited client timestamps.

## Build milestones
- [ ] Define attack data: windup, active/recovery, range, cooldown, resource, hit policy, stun and cancel rules.
- [ ] Validate attacker state, intent and rate via security boundary; create server attack ID and authoritative timeline.
- [ ] Use server Raycast/Blockcast/spatial overlap as appropriate; filter own character and collision groups; resolve target and line of sight.
- [ ] Apply damage and state changes once per target/attack under clear ordering; maintain invulnerability and cancellation rules.
- [ ] Send confirmed feedback to clients; allow local visual prediction without gameplay side effects. Coordinate animation markers with authoritative timeline.

## Regression and failure triage
- [ ] Test two players attacking simultaneously, duplicate hit, wall obstruction and respawn during attack.
- [ ] Test high latency, fast motion, initial overlap and cancel/interrupt transitions.
- [ ] Verify no damage from cosmetic replay or rejected attack.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
