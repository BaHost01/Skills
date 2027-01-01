# Minimum playtest matrix

Copy this table into the feature's evidence log. All checks default to NOT RUN.

| Scenario | Expected result | Status |
|---|---|---|
| Solo smoke | No new Output errors | NOT RUN |
| Server + two clients | Same authoritative state; local prediction reconciles | NOT RUN |
| Respawn and reconnect | Controllers rebind once; no orphan instances | NOT RUN |
| Invalid remote payload | Server rejects without mutation | NOT RUN |
| Duplicate requests and receipts | Exactly one logical grant | NOT RUN |
| Loss, jitter, reorder | Cosmetic messages may drop; state converges | NOT RUN |
| Mobile portrait/landscape | Touch and safe areas work | NOT RUN |
| Gamepad-only | Every primary action reachable, focus restored | NOT RUN |
| Low graphics quality | Gameplay cues remain readable | NOT RUN |
| Asset round trip | Scale, materials, pivot, rig and collision match intent | NOT RUN |
| Repeated rounds | Memory and active connections settle | NOT RUN |
| Store unavailable | No default overwrite or unconfirmed grant | NOT RUN |

Record place revision, Studio version, device, test conditions, expected and observed values, screenshots/log paths, owner and rollback plan.
