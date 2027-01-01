# Implementation worksheet: roblox-vfx-engineering

## Design review
- [ ] Gameplay is server-owned; cosmetic prediction must never grant damage or rewards.
- [ ] Bound emission, lifetime, pool size, simultaneous highlights and camera shake; tune per device.
- [ ] Unreliable messages may be dropped or reordered; never carry critical game state.
- [ ] Avoid full-screen flashes; expose reduced-motion and effects quality settings.

## Build milestones
- [ ] Define effect timeline: anticipation, impact, follow-through; specify silhouette, palette, timing and sound/animation marker IDs.
- [ ] Create reusable attachment-based templates with ParticleEmitter, Beam, Trail or mesh effects; use curves and flipbooks intentionally.
- [ ] Use server-approved effect ID, location, seed and optional sequence; filter recipients by relevance. Clients validate IDs and tolerate absent streamed instances.
- [ ] Pool costly transient objects with a fixed capacity; reset attachment parents, emitters, trails and callbacks on release; reject overflow or degrade gracefully.
- [ ] Implement low/high tiers, distance culling and accessibility; keep visual readability while removing nonessential layers.

## Regression and failure triage
- [ ] Compare close and distant impact shots; ensure effect cleanup after repeated bursts.
- [ ] Test lost/reordered cosmetic events and streaming gaps; gameplay outcome must be identical.
- [ ] Capture mobile p95 frame time and measure worst-case overlapping effect count.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
