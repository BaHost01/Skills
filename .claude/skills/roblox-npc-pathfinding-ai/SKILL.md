---
name: roblox-npc-pathfinding-ai
description: "Build server NPC decisions, navigation and path recovery; not player movement enforcement."
---
# roblox-npc-pathfinding-ai

## Mission & Trigger Boundaries
Build server NPC decisions, navigation and path recovery; not player movement enforcement.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Server owns consequential NPC state and rewards; avoid client-controlled NPC authority.
- Bound path computations and expensive perception per tick; stagger updates by relevance.
- Cancel stale paths and connections when state changes or NPC despawns.
- Do not treat a successful path computation as proof the NPC reached its goal.

## Step-by-Step Workflow
1. Define states such as Idle, Patrol, Chase, Attack, Return and Disabled; explicit enter/exit and transition criteria.

2. Configure agent size and path costs from actual rig and level; use server perception and line-of-sight checks.

3. Compute paths with protected calls; track generation IDs and discard stale results after target change.

4. Handle blocked forward waypoints, timeout/stuck, moving targets and unreachable goals with bounded repath/backoff.

5. Budget near/far tick frequency and max concurrent computations; destroy listeners and ownership state on despawn.

## Good vs. Bad Patterns
Bad: recompute every NPC path every Heartbeat. Good: queue a bounded number of repaths, prioritize nearby NPCs and reuse a valid path until conditions change.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Test closed door, blocked path, disappearing target, despawn and unreachable destination.
- Stress representative NPC count and report p95 tick duration and path queue length.
- Check ownership and server-observed combat outcomes with two clients.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
