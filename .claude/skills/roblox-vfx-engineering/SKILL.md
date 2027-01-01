---
name: roblox-vfx-engineering
description: "Build gameplay feedback, particles, beams, trails, hit-stop and cosmetic replication; not authoritative hits."
---
# roblox-vfx-engineering

## Mission & Trigger Boundaries
Build gameplay feedback, particles, beams, trails, hit-stop and cosmetic replication; not authoritative hits.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Gameplay is server-owned; cosmetic prediction must never grant damage or rewards.
- Bound emission, lifetime, pool size, simultaneous highlights and camera shake; tune per device.
- Unreliable messages may be dropped or reordered; never carry critical game state.
- Avoid full-screen flashes; expose reduced-motion and effects quality settings.

## Step-by-Step Workflow
1. Define effect timeline: anticipation, impact, follow-through; specify silhouette, palette, timing and sound/animation marker IDs.

2. Create reusable attachment-based templates with ParticleEmitter, Beam, Trail or mesh effects; use curves and flipbooks intentionally.

3. Use server-approved effect ID, location, seed and optional sequence; filter recipients by relevance. Clients validate IDs and tolerate absent streamed instances.

4. Pool costly transient objects with a fixed capacity; reset attachment parents, emitters, trails and callbacks on release; reject overflow or degrade gracefully.

5. Implement low/high tiers, distance culling and accessibility; keep visual readability while removing nonessential layers.

## Good vs. Bad Patterns
Bad: server clones hundreds of replicated particles per swing. Good: server sends a small validated cosmetic event; clients emit a capped burst locally. A predicted swing effect is reconciled when the server rejects the intent.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Compare close and distant impact shots; ensure effect cleanup after repeated bursts.
- Test lost/reordered cosmetic events and streaming gaps; gameplay outcome must be identical.
- Capture mobile p95 frame time and measure worst-case overlapping effect count.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
