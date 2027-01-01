---
name: roblox-performance-profiling
description: "Measure and optimize frame time, script costs, memory, streaming and instance counts; not feature design."
---
# roblox-performance-profiling

## Mission & Trigger Boundaries
Measure and optimize frame time, script costs, memory, streaming and instance counts; not feature design.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Measure baseline before optimizing; same place, device, player count and workload for comparisons.
- Prefer frame-time percentiles and memory trend over average FPS alone.
- Do not disable security or correctness to improve benchmarks.
- Streaming changes require explicit tests for missing instances and lifecycle.

## Step-by-Step Workflow
1. Specify workload, device tier, target frame time, p95, server tick, memory and network budget; distinguish project targets from engine limits.

2. Capture MicroProfiler and ScriptProfiler, record scene conditions and identify actual bottleneck.

3. Instrument targeted regions with balanced debug.profilebegin/end calls; track allocations and active objects.

4. Change one cause at a time: batching, culling, event-driven updates, pooling or streaming; check behavior under respawn and load.

5. Compare repeated captures; document delta and rollback if regression or correctness loss; escalate graphics and network ownership to relevant skills.

## Good vs. Bad Patterns
Bad: replace all loops with tasks and call it optimized. Good: identify a measured allocation hotspot, reduce allocations, repeat identical test and compare p95 with memory trend.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Save before/after capture and workload metadata; verify improvement exceeds normal run variance.
- Test streaming gaps, memory plateau after repeated rounds and mobile worst-case effects.
- Reject claims lacking reproducible evidence.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
