---
name: roblox-combat-and-hitboxes
description: "Implement authoritative melee, projectiles, hit windows and combat state transitions; not effect authoring."
---
# roblox-combat-and-hitboxes

## Mission & Trigger Boundaries
Implement authoritative melee, projectiles, hit windows and combat state transitions; not effect authoring.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Client sends attack intent, not damage, target authority or cooldown completion.
- Server owns state machine and damage; attack IDs deduplicate hits per intended hit window.
- Use swept server queries with explicit filters; account for initial overlap and streaming limitations.
- Lag compensation is bounded and based on server-observed history, never unlimited client timestamps.

## Step-by-Step Workflow
1. Define attack data: windup, active/recovery, range, cooldown, resource, hit policy, stun and cancel rules.

2. Validate attacker state, intent and rate via security boundary; create server attack ID and authoritative timeline.

3. Use server Raycast/Blockcast/spatial overlap as appropriate; filter own character and collision groups; resolve target and line of sight.

4. Apply damage and state changes once per target/attack under clear ordering; maintain invulnerability and cancellation rules.

5. Send confirmed feedback to clients; allow local visual prediction without gameplay side effects. Coordinate animation markers with authoritative timeline.

## Good vs. Bad Patterns
Bad: client sends target and damage and the server applies both. Good: server validates AttackIntent, queries a swept volume, checks target state and computes damage from server configuration.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Test two players attacking simultaneously, duplicate hit, wall obstruction and respawn during attack.
- Test high latency, fast motion, initial overlap and cancel/interrupt transitions.
- Verify no damage from cosmetic replay or rejected attack.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
