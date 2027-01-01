# Implementation worksheet: roblox-performance-profiling

## Design review
- [ ] Measure baseline before optimizing; same place, device, player count and workload for comparisons.
- [ ] Prefer frame-time percentiles and memory trend over average FPS alone.
- [ ] Do not disable security or correctness to improve benchmarks.
- [ ] Streaming changes require explicit tests for missing instances and lifecycle.

## Build milestones
- [ ] Specify workload, device tier, target frame time, p95, server tick, memory and network budget; distinguish project targets from engine limits.
- [ ] Capture MicroProfiler and ScriptProfiler, record scene conditions and identify actual bottleneck.
- [ ] Instrument targeted regions with balanced debug.profilebegin/end calls; track allocations and active objects.
- [ ] Change one cause at a time: batching, culling, event-driven updates, pooling or streaming; check behavior under respawn and load.
- [ ] Compare repeated captures; document delta and rollback if regression or correctness loss; escalate graphics and network ownership to relevant skills.

## Regression and failure triage
- [ ] Save before/after capture and workload metadata; verify improvement exceeds normal run variance.
- [ ] Test streaming gaps, memory plateau after repeated rounds and mobile worst-case effects.
- [ ] Reject claims lacking reproducible evidence.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
