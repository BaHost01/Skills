# Implementation worksheet: roblox-physics-and-constraints

## Design review
- [ ] Use modern constraints and explicit attachment coordinate frames.
- [ ] Set authority per assembly; server ownership for critical objects when justified, with responsiveness trade-offs.
- [ ] Use bounded forces and torque; avoid destabilizing competing controllers.
- [ ] Do not trust client physics outcomes for rewards or damage.

## Build milestones
- [ ] Map assemblies, mass, anchored parts, collision groups, intended degrees of freedom and ownership.
- [ ] Select LinearVelocity, AlignPosition, AlignOrientation, VectorForce, HingeConstraint or SpringConstraint for actual mechanical requirement.
- [ ] Place attachments and tune limits/force using realistic mass and acceleration targets; change one parameter at a time.
- [ ] Assign network ownership intentionally when possible; handle seat changes and resets; route gameplay validation to server.
- [ ] Add safe recovery for runaway velocities, stuck mechanisms and invalid state; test with representative collision geometry.

## Regression and failure triage
- [ ] Test low/high mass, collisions, seat handoff and latency with two clients.
- [ ] Measure stability, overshoot and settle time; inspect assemblies and constraints.
- [ ] Verify unauthorized client motion cannot trigger critical server outcomes.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
