# Evidence and release gates

Record revision, environment, Studio/Blender versions, device, test input, expected and actual result, status, and artifact path. Use PASS, FAIL, BLOCKED, NOT RUN. Never silently treat missing tools as success.

| Gate | Evidence required |
|---|---|
| Structure | Validator output, exact skill/agent count |
| Luau | Typechecker/linter output against actual project |
| Security | Local invalid-input, unauthorized action, replay and rate tests |
| Studio | Two-client server test, Output log, screenshots |
| Blender | Evaluated mesh audit, exported file round trip, Studio import |
| Performance | Comparable before/after frame-time and memory captures |
| Persistence | Mock failures, duplicate receipt and session conflict tests |
| Release | Review, rollback plan, no unapproved production writes |

Initial repository creation has no target Roblox place or Blender scene. All runtime gates are NOT RUN until evidence exists.
