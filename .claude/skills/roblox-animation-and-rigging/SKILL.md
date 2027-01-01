---
name: roblox-animation-and-rigging
description: "Implement runtime Animator tracks, blending, rig compatibility, markers and IK; not Blender mesh topology."
---
# roblox-animation-and-rigging

## Mission & Trigger Boundaries
Implement runtime Animator tracks, blending, rig compatibility, markers and IK; not Blender mesh topology.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Use Animator ownership and correct replication context; verify server-created Animator where required.
- Cache tracks per live Animator and dispose marker connections on character replacement.
- Animation markers may drive local feedback but not trusted damage authorization.
- Respect rig scale and attachment compatibility; do not force R6 and R15 to share incompatible clips.

## Step-by-Step Workflow
1. Identify rig, animation asset ownership, rest pose, movement set and intended priority layers.

2. Import/author clips with clear naming, loop intent, timing and marker names; verify root motion expectations.

3. Load tracks via Animator, cache by state, define blend times/priority and transitions; avoid restarting the same track each frame.

4. Route marker signals to audio/VFX via scoped connections; handle interrupted tracks and cleanup.

5. Use IKControl when supported for procedural contact, tune weights and limits; test animation at multiple body scales and network roles.

## Good vs. Bad Patterns
Bad: load a new track on every movement frame and connect a permanent marker listener. Good: cache the track, transition once per state change, disconnect on respawn and let server timeline decide damage.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Test R6/R15/custom rig as applicable, locomotion blend, interrupts and respawn.
- Verify markers fire at intended moments without duplicates and replication behaves with two clients.
- Capture representative deformation and foot/contact alignment.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
