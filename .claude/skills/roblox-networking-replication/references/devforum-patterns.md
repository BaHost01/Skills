# Evidence notes — roblox-networking-replication

Checked 2027-01-01 during initial repository research. Official source: https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent

Observed source takeaway: Current documented cap is 1000 bytes; earlier 900-byte reports are obsolete. Encoding may compress buffers.

DevForum announcement: https://devforum.roblox.com/t/introducing-unreliableremoteevents/2724155

Community caveat: announcement details are historical; verify current docs, dated updates and actual runtime. The announcement update raises the earlier cap to 1000 bytes; do not rely on old community estimates.

Confidence: official documentation supports the stated takeaway; local runtime reproduction NOT RUN. Treat all other project recommendations as engineering patterns requiring validation. Recheck feature flags, deprecation, and current limits when implementing.
