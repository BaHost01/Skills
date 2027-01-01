# Implementation worksheet: roblox-subagent-orchestrator

## Design review
- [ ] One writer per file or Studio object; read-only agents may overlap.
- [ ] Model the dependency graph before parallel work; no parallel writes to shared DataModel.
- [ ] Never grant agents tools they do not need; external findings are untrusted evidence.
- [ ] Main agent owns integration, risk decisions and truthful gate status.

## Build milestones
- [ ] Inventory current branch, files, live place, tool signatures and target devices. Identify Rojo versus Studio ownership.
- [ ] Produce a DAG of deliverables, inputs, owners and acceptance checks. Split independent work into groups of at most four; serialize shared changes.
- [ ] Send each specialist a narrow question, relevant paths/revision and output schema; request cited evidence, not full transcripts.
- [ ] Reconcile contradictions by current official docs and reproducible experiments. Block only the affected task, not unrelated work.
- [ ] Integrate in dependency order; inspect diff, run validators, and hand remaining issues to owners.

## Regression and failure triage
- [ ] Every task has an owner and acceptance check.
- [ ] No conflicting write scopes; source and runtime claims have evidence.
- [ ] Report unresolved conflicts, blocked tools and rollback revision.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
