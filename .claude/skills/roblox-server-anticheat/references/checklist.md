# Implementation worksheet: roblox-server-anticheat

## Design review
- [ ] Do not trust client anti-cheat or client-owned physics as proof.
- [ ] Never ban solely from one noisy movement sample; distinguish correction from punishment.
- [ ] Server-issued movement allowances are bounded by reason, time and magnitude, and cannot be minted by clients.
- [ ] Do not grant an unrestricted tolerance based on reported ping.

## Build milestones
- [ ] Define legal movement states, terrain/vehicle constraints and server-authorized impulses.
- [ ] Track server-observed position history with monotonic timestamps; discard invalid or stale samples; account for respawn and ownership changes.
- [ ] Compute horizontal and vertical envelopes using bounded elapsed time and known abilities; use server spatial checks where appropriate.
- [ ] Apply correction to safe state first; score independent repeated anomalies with decay and record context; route severe repeated evidence to review.
- [ ] Use test profiles for jitter, low FPS, teleport, knockback, vehicles and collisions; tune thresholds to the game's actual mechanics.

## Regression and failure triage
- [ ] Simulate valid high-latency movement and packet gaps; measure false-positive rate.
- [ ] Test unauthorized movement in a private fixture; verify server correction and cooldown enforcement.
- [ ] Review evidence retention, recovery behavior and network ownership.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
