---
name: roblox-studio-mcp-workflow
description: "Operate an authorized Roblox Studio session through discovered MCP tools and coordinate Rojo ownership; not domain implementation."
---
# roblox-studio-mcp-workflow

## Mission & Trigger Boundaries
Operate an authorized Roblox Studio session through discovered MCP tools and coordinate Rojo ownership; not domain implementation.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Discover actual MCP capabilities, current place and session before edits.
- Do not publish, upload assets, change production data or open another place without authorization.
- Read before write; use exact paths and capture baseline; no broad destructive scripts.
- Never edit the same source simultaneously through Rojo and Studio.

## Step-by-Step Workflow
1. Connect using official setup; list tools and inspect current place identity and hierarchy.

2. Choose authority per object (filesystem or Studio). Save reversible baseline or request checkpoint when necessary.

3. Read target object properties and script source; perform minimal deterministic edit in correct context; read back.

4. Start isolated playtest only when supported; collect Output, server/client observations, screenshots and profiler evidence if relevant.

5. Stop test, re-inspect edit mode, report changed paths, results, warnings and rollback; mark unavailable tools BLOCKED.

## Good vs. Bad Patterns
Bad: assume a generate_mesh or playtest tool exists and say the scene was edited. Good: discover tool names, inspect the exact Explorer path, apply a reversible edit and read back its property.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Confirm intended place and no accidental live changes.
- Verify Output before/after, server plus client test and screenshot for visual modifications.
- Record actual tool calls/results and distinguish static from live evidence.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
