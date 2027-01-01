# Implementation worksheet: roblox-studio-mcp-workflow

## Design review
- [ ] Discover actual MCP capabilities, current place and session before edits.
- [ ] Do not publish, upload assets, change production data or open another place without authorization.
- [ ] Read before write; use exact paths and capture baseline; no broad destructive scripts.
- [ ] Never edit the same source simultaneously through Rojo and Studio.

## Build milestones
- [ ] Connect using official setup; list tools and inspect current place identity and hierarchy.
- [ ] Choose authority per object (filesystem or Studio). Save reversible baseline or request checkpoint when necessary.
- [ ] Read target object properties and script source; perform minimal deterministic edit in correct context; read back.
- [ ] Start isolated playtest only when supported; collect Output, server/client observations, screenshots and profiler evidence if relevant.
- [ ] Stop test, re-inspect edit mode, report changed paths, results, warnings and rollback; mark unavailable tools BLOCKED.

## Regression and failure triage
- [ ] Confirm intended place and no accidental live changes.
- [ ] Verify Output before/after, server plus client test and screenshot for visual modifications.
- [ ] Record actual tool calls/results and distinguish static from live evidence.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
