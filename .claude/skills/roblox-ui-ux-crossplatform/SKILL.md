---
name: roblox-ui-ux-crossplatform
description: "Build responsive UI, input mappings, localization and accessibility; not server economy or asset generation."
---
# roblox-ui-ux-crossplatform

## Mission & Trigger Boundaries
Build responsive UI, input mappings, localization and accessibility; not server economy or asset generation.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Every action has touch, keyboard/mouse and gamepad coverage where supported.
- Do not hardcode one screen resolution; honor safe areas, text scaling and localization.
- Color is not the only status signal; focus, contrast and reduced motion are explicit.
- UI expresses server-confirmed state and intent; cannot grant items or rewards.

## Step-by-Step Workflow
1. Create screen/state flow including loading, empty, error, success and disabled states; define focus order.

2. Use responsive layouts, constraints, list/grid layout and safe-area-aware sizing; test long localized strings.

3. Map semantic actions using available Input Action System or project-compatible action bindings; audit default control collisions.

4. Use a state controller with scoped events and idempotent Show/Hide; cancel tweens and release focus on close/respawn.

5. Add sound/visual affordances, touch ergonomics and gamepad navigation; avoid persistent full-screen effects.

## Good vs. Bad Patterns
Bad: click-only inventory with absolute desktop positions and client-granted purchase. Good: Activated/action binding routes one intent, controller handles pending/error, server snapshot updates item count.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Test phone portrait/landscape, desktop ultrawide, gamepad-only and live input switching.
- Check focus recovery, safe area, long text, contrast and reduced motion.
- Open/close repeatedly and verify no duplicate action handlers.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
