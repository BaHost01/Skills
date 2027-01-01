---
name: roblox-server-anticheat
description: "Implement server-owned movement and gameplay enforcement with false-positive control; not remote schema design."
---
# roblox-server-anticheat

## Mission & Trigger Boundaries
Implement server-owned movement and gameplay enforcement with false-positive control; not remote schema design.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Do not trust client anti-cheat or client-owned physics as proof.
- Never ban solely from one noisy movement sample; distinguish correction from punishment.
- Server-issued movement allowances are bounded by reason, time and magnitude, and cannot be minted by clients.
- Do not grant an unrestricted tolerance based on reported ping.

## Step-by-Step Workflow
1. Define legal movement states, terrain/vehicle constraints and server-authorized impulses.

2. Track server-observed position history with monotonic timestamps; discard invalid or stale samples; account for respawn and ownership changes.

3. Compute horizontal and vertical envelopes using bounded elapsed time and known abilities; use server spatial checks where appropriate.

4. Apply correction to safe state first; score independent repeated anomalies with decay and record context; route severe repeated evidence to review.

5. Use test profiles for jitter, low FPS, teleport, knockback, vehicles and collisions; tune thresholds to the game's actual mechanics.

## Good vs. Bad Patterns
Bad: kick whenever position delta exceeds a single constant. Good: compare movement with the authorized state envelope; consume only server-recorded dash allowance and correct impossible movement without immediate punishment.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Simulate valid high-latency movement and packet gaps; measure false-positive rate.
- Test unauthorized movement in a private fixture; verify server correction and cooldown enforcement.
- Review evidence retention, recovery behavior and network ownership.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
