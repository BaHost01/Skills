# Evidence notes — roblox-luau-architecture

Checked 2027-01-01 during initial repository research. Official source: https://create.roblox.com/docs/scripting/multithreading

Observed source takeaway: Actor placement alone does not parallelize code; thread safety and independent work matter.

DevForum-specific research gap: no directly applicable thread was verified for this domain in the initial sweep. Search Announcements, Community Resources, Tutorials and relevant Support categories before asserting community consensus.

Confidence: official documentation supports the stated takeaway; local runtime reproduction NOT RUN. Treat all other project recommendations as engineering patterns requiring validation. Recheck feature flags, deprecation, and current limits when implementing.
