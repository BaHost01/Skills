---
name: roblox-physics-and-constraints
description: "Build assemblies, constraints, vehicles, collision and ownership; not anti-cheat enforcement policy."
---
# roblox-physics-and-constraints

## Mission & Trigger Boundaries
Build assemblies, constraints, vehicles, collision and ownership; not anti-cheat enforcement policy.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Use modern constraints and explicit attachment coordinate frames.
- Set authority per assembly; server ownership for critical objects when justified, with responsiveness trade-offs.
- Use bounded forces and torque; avoid destabilizing competing controllers.
- Do not trust client physics outcomes for rewards or damage.

## Step-by-Step Workflow
1. Map assemblies, mass, anchored parts, collision groups, intended degrees of freedom and ownership.

2. Select LinearVelocity, AlignPosition, AlignOrientation, VectorForce, HingeConstraint or SpringConstraint for actual mechanical requirement.

3. Place attachments and tune limits/force using realistic mass and acceleration targets; change one parameter at a time.

4. Assign network ownership intentionally when possible; handle seat changes and resets; route gameplay validation to server.

5. Add safe recovery for runaway velocities, stuck mechanisms and invalid state; test with representative collision geometry.

## Good vs. Bad Patterns
Bad: infinite force plus conflicting orientation controller on every part. Good: one assembly controller with explicit limits, attachments and monitored ownership transitions.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Test low/high mass, collisions, seat handoff and latency with two clients.
- Measure stability, overshoot and settle time; inspect assemblies and constraints.
- Verify unauthorized client motion cannot trigger critical server outcomes.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
