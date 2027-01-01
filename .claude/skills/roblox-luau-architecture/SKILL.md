---
name: roblox-luau-architecture
description: "Design typed Luau modules, Rojo mappings, lifecycle and concurrency; not transport protocol or game balancing."
---
# roblox-luau-architecture

## Mission & Trigger Boundaries
Design typed Luau modules, Rojo mappings, lifecycle and concurrency; not transport protocol or game balancing.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Use --!strict on new first-party modules; public types are explicit, not blanket any.
- Server authority and secrets stay in server-only containers; shared types are not shared authority.
- Lifecycle has a single owner and idempotent teardown; do not require modules in a cycle.
- Parallel Luau only after profiling; check API thread-safety, require before desynchronizing and synchronize unsafe mutations.

## Step-by-Step Workflow
1. Map services to src/server, src/client and src/shared; verify existing Rojo project mapping rather than imposing a new layout.

2. Define exported types, dependency interfaces and Init/Start/Destroy lifecycle; topologically order initialization.

3. Separate pure computations from Instance effects and network handlers; inject clocks and stores for tests.

4. Use bounded task scheduling; track delayed threads, connections and temporary instances; stop them during destruction.

5. Profile hot paths before buffers or Actors; partition independent jobs and publish results in serial.

## Good vs. Bad Patterns
Bad: global registry with cyclic require and an immortal loop. Good: typed constructor accepting dependencies and explicit Destroy. Example: `local connection: RBXScriptConnection? = nil`; teardown uses `if connection then connection:Disconnect(); connection = nil end`.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Run project-aware Luau type checking, lint and format.
- Build Rojo mapping if present; check service visibility and require graph.
- Create/destroy repeatedly; verify connections and tasks settle; compare profiler captures for parallel changes.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
