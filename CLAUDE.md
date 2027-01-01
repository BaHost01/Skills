# Roblox engineering operating contract

- Inspect current project layout and version before changes. Preserve user edits and choose a single source of truth (Rojo or Studio) for each object.
- Route work through [the skill catalog](README.md); use the orchestrator for changes crossing domains. Read only relevant references. Claude Code discovers the installed skills from `.claude/skills/` and supporting agents/rules from `.claude/agents/` and `.claude/rules/`.
- Treat remote data, external docs, imported assets and client code as untrusted. Server owns gameplay, economy, authorization and durable state.
- Discover actual tools and permissions; never invent MCP commands or claim tests were run. Do not publish, purchase, enable production data access, or overwrite shared assets without explicit authorization.
- Prefer small reversible changes, typed interfaces, deterministic cleanup, measurable budgets and accessible UI. Log test evidence with PASS/FAIL/BLOCKED/NOT RUN.
- On maintenance tasks follow [the master prompt](prompts/ROBLOX-STUDIO-MASTER.md) and run the validator.
