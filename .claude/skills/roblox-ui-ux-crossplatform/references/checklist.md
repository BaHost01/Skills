# Implementation worksheet: roblox-ui-ux-crossplatform

## Design review
- [ ] Every action has touch, keyboard/mouse and gamepad coverage where supported.
- [ ] Do not hardcode one screen resolution; honor safe areas, text scaling and localization.
- [ ] Color is not the only status signal; focus, contrast and reduced motion are explicit.
- [ ] UI expresses server-confirmed state and intent; cannot grant items or rewards.

## Build milestones
- [ ] Create screen/state flow including loading, empty, error, success and disabled states; define focus order.
- [ ] Use responsive layouts, constraints, list/grid layout and safe-area-aware sizing; test long localized strings.
- [ ] Map semantic actions using available Input Action System or project-compatible action bindings; audit default control collisions.
- [ ] Use a state controller with scoped events and idempotent Show/Hide; cancel tweens and release focus on close/respawn.
- [ ] Add sound/visual affordances, touch ergonomics and gamepad navigation; avoid persistent full-screen effects.

## Regression and failure triage
- [ ] Test phone portrait/landscape, desktop ultrawide, gamepad-only and live input switching.
- [ ] Check focus recovery, safe area, long text, contrast and reduced motion.
- [ ] Open/close repeatedly and verify no duplicate action handlers.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
