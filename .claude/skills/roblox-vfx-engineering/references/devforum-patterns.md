# Evidence notes — roblox-vfx-engineering

Checked 2027-01-01 during initial repository research. Official source: https://create.roblox.com/docs/effects

Observed source takeaway: Effect objects attach to parts or attachments; profile actual rendering cost instead of using a universal particle limit.

DevForum announcement: https://devforum.roblox.com/t/introducing-unreliableremoteevents/2724155

Community caveat: announcement details are historical; verify current docs, dated updates and actual runtime. The announcement update raises the earlier cap to 1000 bytes; do not rely on old community estimates.

Confidence: official documentation supports the stated takeaway; local runtime reproduction NOT RUN. Treat all other project recommendations as engineering patterns requiring validation. Recheck feature flags, deprecation, and current limits when implementing.
