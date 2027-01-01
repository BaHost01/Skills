---
paths:
  - "**/*.luau"
  - "**/*.lua"
---
# Luau engineering rule

Use --!strict for first-party new code. Do not weaken existing types to silence errors. Isolate legacy/vendor exceptions and document migration. Use explicit exported contracts and bounded data validation at runtime; static annotations do not validate remote payloads. Use task scheduling primitives, Animator, spatial queries and modern constraints for new implementations; legacy APIs may be discussed only for migration. Server computes permissions, damage, prices, inventory, cooldowns and rewards. Validate finite numbers, strings, schema size, ownership, state, distance and per-player/action rate before mutation. Never yield between checking and committing an in-memory invariant unless a lock or transaction contract covers it. Own every connection, instance and delayed task; dispose on teardown and respawn. No circular dependencies; no hidden global state or secrets in replicated code. Run available type checks, format/lint, and targeted tests; state unavailable checks explicitly.
