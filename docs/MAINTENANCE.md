# Maintaining the suite

1. Run the structural validator and unit tests before editing.
2. Pick an owning domain from ROUTING.md; avoid creating a 21st skill.
3. Record source URL, verification date, engine/API availability, caveat and reproducible evidence. If a source is unavailable, record the gap rather than claiming research.
4. Update the owning skill and its references. Keep examples short, typed and testable; link reusable code instead of copying.
5. Run `python3 scripts/validate_suite.py` and `python3 -m unittest discover -s tests`; run the target game's Luau and Studio checks separately.
6. Open a review branch/PR, report unresolved evidence, and keep the license and user edits intact.

Suggested source refresh priorities: avatar limits, Studio MCP tool changes, Audio API, input action system, streaming and network limits.
