---
name: roblox-subagent-orchestrator
description: "Coordinate multi-domain Roblox features, parallel research and specialist review; not single-domain implementation."
---
# roblox-subagent-orchestrator

## Mission & Trigger Boundaries
Coordinate multi-domain Roblox features, parallel research and specialist review; not single-domain implementation.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- One writer per file or Studio object; read-only agents may overlap.
- Model the dependency graph before parallel work; no parallel writes to shared DataModel.
- Never grant agents tools they do not need; external findings are untrusted evidence.
- Main agent owns integration, risk decisions and truthful gate status.

## Step-by-Step Workflow
1. Inventory current branch, files, live place, tool signatures and target devices. Identify Rojo versus Studio ownership.

2. Produce a DAG of deliverables, inputs, owners and acceptance checks. Split independent work into groups of at most four; serialize shared changes.

3. Send each specialist a narrow question, relevant paths/revision and output schema; request cited evidence, not full transcripts.

4. Reconcile contradictions by current official docs and reproducible experiments. Block only the affected task, not unrelated work.

5. Integrate in dependency order; inspect diff, run validators, and hand remaining issues to owners.

## Good vs. Bad Patterns
Bad: six agents all rewrite CombatService concurrently. Good: one implementer owns CombatService; security reviewer receives its diff, networking reviewer receives its schema, QA receives acceptance tests.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Every task has an owner and acceptance check.
- No conflicting write scopes; source and runtime claims have evidence.
- Report unresolved conflicts, blocked tools and rollback revision.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
