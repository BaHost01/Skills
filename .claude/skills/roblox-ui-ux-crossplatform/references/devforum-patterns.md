# Evidence notes — roblox-ui-ux-crossplatform

Checked 2027-01-01 during initial repository research. Official source: https://create.roblox.com/docs/projects/cross-platform

Observed source takeaway: Input Action System supports hardware-specific bindings; audit collisions with default player controls.

DevForum announcement: https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416/

Community caveat: announcement details are historical; verify current docs, dated updates and actual runtime. Audit custom bindings against default player scripts, especially after switching hardware.

Confidence: official documentation supports the stated takeaway; local runtime reproduction NOT RUN. Treat all other project recommendations as engineering patterns requiring validation. Recheck feature flags, deprecation, and current limits when implementing.
