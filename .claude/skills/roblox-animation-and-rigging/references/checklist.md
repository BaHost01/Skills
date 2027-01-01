# Implementation worksheet: roblox-animation-and-rigging

## Design review
- [ ] Use Animator ownership and correct replication context; verify server-created Animator where required.
- [ ] Cache tracks per live Animator and dispose marker connections on character replacement.
- [ ] Animation markers may drive local feedback but not trusted damage authorization.
- [ ] Respect rig scale and attachment compatibility; do not force R6 and R15 to share incompatible clips.

## Build milestones
- [ ] Identify rig, animation asset ownership, rest pose, movement set and intended priority layers.
- [ ] Import/author clips with clear naming, loop intent, timing and marker names; verify root motion expectations.
- [ ] Load tracks via Animator, cache by state, define blend times/priority and transitions; avoid restarting the same track each frame.
- [ ] Route marker signals to audio/VFX via scoped connections; handle interrupted tracks and cleanup.
- [ ] Use IKControl when supported for procedural contact, tune weights and limits; test animation at multiple body scales and network roles.

## Regression and failure triage
- [ ] Test R6/R15/custom rig as applicable, locomotion blend, interrupts and respawn.
- [ ] Verify markers fire at intended moments without duplicates and replication behaves with two clients.
- [ ] Capture representative deformation and foot/contact alignment.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
