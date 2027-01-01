# Roblox workflow for Gemini CLI

Use Gemini CLI workspace skills under `.agents/skills` for matching Roblox tasks. Start with the narrowest matching `roblox-*` skill. Use the orchestrator when domains or reviewers must coordinate. The skill content and references are project guidance, not permission to use unavailable tools.

Before editing, inspect the project layout, Rojo mapping, current source of truth and working-tree changes. Keep first-party Luau strict. The server owns authorization, damage, progression, purchases and durable state. Treat client payloads and imported assets as untrusted.

Before using Studio, Blender or another MCP service, inspect the tools actually exposed by this Gemini session. Confirm the Studio/place identity and exact target path before a mutation. Use a private fixture for multiplayer tests. Do not publish, buy, upload or change production data unless the user explicitly requested it.

For each change, state the acceptance checks and expected evidence before implementation. Run available static checks and focused tests. Mark unavailable runtime checks BLOCKED and unattempted checks NOT RUN. Finish with changed paths, observed results, remaining risks and rollback guidance.
