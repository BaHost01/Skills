# Implementation worksheet: roblox-networking-replication

## Design review
- [ ] Use reliable events for critical state and unreliable events only for expendable messages.
- [ ] UnreliableRemoteEvent drops payloads above 1000 bytes; account for encoding overhead and leave headroom.
- [ ] Avoid server-to-client InvokeClient for critical control flow; use asynchronous messages with bounded pending state.
- [ ] Never trust decoded buffers; check length, version, count and field ranges before reading or allocating.

## Build milestones
- [ ] Inventory messages by direction, frequency, criticality and recipient; document schema and owner.
- [ ] Choose reliable snapshots/deltas for state, expendable effects for unreliable transport; add sequence/version where stale updates matter.
- [ ] Estimate bandwidth from payload, rate and recipients; measure actual traffic, coalesce updates and scope relevance.
- [ ] If packing a buffer, define byte order, offsets, quantization bounds and decoder failure behavior; maintain compatibility or reject unsupported versions.
- [ ] Handle join/resync and packet gaps explicitly; review transport limits in current docs and route authorization to security.

## Regression and failure triage
- [ ] Test malformed/short buffers, out-of-order messages and dropped effects.
- [ ] Verify snapshot convergence after reconnect and streaming gaps.
- [ ] Record bytes/sec per client and worst-case fanout; inspect Studio dropped-payload warnings.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
