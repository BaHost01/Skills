---
name: roblox-networking-replication
description: "Design remote transport, schema serialization, relevance, sequencing and bandwidth; not business authorization."
---
# roblox-networking-replication

## Mission & Trigger Boundaries
Design remote transport, schema serialization, relevance, sequencing and bandwidth; not business authorization.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Use reliable events for critical state and unreliable events only for expendable messages.
- UnreliableRemoteEvent drops payloads above 1000 bytes; account for encoding overhead and leave headroom.
- Avoid server-to-client InvokeClient for critical control flow; use asynchronous messages with bounded pending state.
- Never trust decoded buffers; check length, version, count and field ranges before reading or allocating.

## Step-by-Step Workflow
1. Inventory messages by direction, frequency, criticality and recipient; document schema and owner.

2. Choose reliable snapshots/deltas for state, expendable effects for unreliable transport; add sequence/version where stale updates matter.

3. Estimate bandwidth from payload, rate and recipients; measure actual traffic, coalesce updates and scope relevance.

4. If packing a buffer, define byte order, offsets, quantization bounds and decoder failure behavior; maintain compatibility or reject unsupported versions.

5. Handle join/resync and packet gaps explicitly; review transport limits in current docs and route authorization to security.

## Good vs. Bad Patterns
Bad: send full inventory each frame on an unreliable remote. Good: reliable initial inventory snapshot plus bounded versioned deltas; unreliable aim or cosmetic samples can be superseded by newer sequence values.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Test malformed/short buffers, out-of-order messages and dropped effects.
- Verify snapshot convergence after reconnect and streaming gaps.
- Record bytes/sec per client and worst-case fanout; inspect Studio dropped-payload warnings.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
