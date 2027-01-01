# Source register

Initial research checked 2027-01-01. Official docs take precedence; URLs below were surfaced in research. Per-skill references distinguish verified source observations from suggested follow-up. No claim of exhaustive DevForum consensus or local engine tests.

- https://code.claude.com/docs/en/skills — skill discovery and metadata; avoid broad implicit tool access.
- https://code.claude.com/docs/en/features-overview — rules versus skills and path scoping.
- https://create.roblox.com/docs/studio/mcp — live Studio capabilities; configure client and discover tools.
- https://create.roblox.com/docs/scripting/security/client-server-boundary — validation and rate limits.
- https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent — unordered, lossy, 1000-byte payload cap.
- https://devforum.roblox.com/t/introducing-unreliableremoteevents/2724155 — announcement update raises earlier cap to 1000 bytes; use official current reference.
- https://create.roblox.com/docs/audio/objects — audio stream graphs and effects.
- https://create.roblox.com/docs/studio/importer — import format and options.
- https://create.roblox.com/docs/onboarding/artists — general 20,000 triangle cap, avatar budgets differ.
- https://create.roblox.com/docs/art/modeling/specifications — class-specific mesh specifications.
- https://create.roblox.com/docs/avatar/rigid-accessories/specifications — accessory-specific limits.
- https://devforum.roblox.com/t/gltf-export-beta-available-now/3905928 — historical announcement; verify current permissions and supported features.
- https://devforum.roblox.com/t/full-release-3d-import-queue/3784554 — batch import announcement.
- https://create.roblox.com/docs/cloud-services/data-stores/best-practices — ordered retries, uncertain outcomes.
- https://create.roblox.com/docs/performance-optimization/microprofiler — frame captures and measurement.
- https://create.roblox.com/docs/animation/events — animation markers and Animator.

## Supported AI integration references

Checked 2027-01-01. The install matrix intentionally covers only these three targets.

- Gemini CLI Agent Skills and workspace discovery: https://geminicli.com/docs/cli/skills/ — documents `.agents/skills/` as an interoperable workspace alias and distinguishes skill activation from persistent `GEMINI.md` context.
- Claude Code skills: https://code.claude.com/docs/en/skills — project skills use `.claude/skills/` with `SKILL.md` frontmatter and progressive disclosure.
- ChatGPT Projects: https://help.openai.com/en/articles/10169521-projects-in-chatgpt — Projects support uploaded reference files and project-level instructions. The suite prepares files and prompt packs locally. It does not create or connect to a Project.

## Verified DevForum observations

Checked 2027-01-01. These are specific release notes, tutorials or reports, not universal consensus. Follow-up claims were limited to the retrieved thread content.

- Studio MCP multi-agent update: https://devforum.roblox.com/t/studio-mcp-multi-agent-improvements-and-connected-ai-clients/4820583 — MCP tools now take `studio_id`; refresh IDs after a place closes.
- Parallel Luau v2: https://devforum.roblox.com/t/parallel-luau-version-2-release/2399970 — Actor Messaging is asynchronous and SharedTable supports shared parallel state; still check thread safety and mutation ownership.
- Audio API tutorial: https://devforum.roblox.com/t/a-simple-guide-to-the-audio-api/3132049 — AudioPlayer/Emitter/Listener routing clarifies graph setup; verify class properties against current Creator Hub docs.
- Assistant mesh generation: https://devforum.roblox.com/t/assistant-updates-mesh-generation-new-mcp-server-tools-screenshot-tool-and-more/4527258 — release described batch generation, bounding boxes and triangle limits for generated models; inspect generated output and current documented limits.
- Studio glTF export: https://devforum.roblox.com/t/gltf-export-beta-available-now/3905928 — export permission is limited to assets uploaded to the user's or group's account in the announced beta; confirm current feature state before round-trip export.
- Security community tutorial: https://devforum.roblox.com/t/keeping-your-game-secure-part-1-protecting-remotes/2788472 — reinforces validating client-triggered remote requests on the server; use Creator Hub as the source for current requirements.
- Server Authority full release: https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993 — engine-supported server simulation pairs prediction with rollback; this is a specific architecture requiring compatible simulation code, not a blanket replacement for all validation.
- UnreliableRemoteEvents release: https://devforum.roblox.com/t/introducing-unreliableremoteevents/2724155 — unordered and lossy semantics suit ephemeral visual/sound cues. Current API reference governs payload limits.
- Input Action System full release: https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416/ — hardware bindings and converted player scripts are available; check existing default mappings before adding actions.
- Studio MCP capture/save updates: https://devforum.roblox.com/t/studio-mcp-server-updates-video-capture-saveplace-and-submitfeedback/4998177 — screen capture and video capture are distinct evidence tools; use video only when temporal behavior matters.
- Roblox player-data and purchasing guide: https://devforum.roblox.com/t/implementing-player-data-and-purchasing-systems/2839941 — DataStore requests are asynchronous and budgeted; common implementations keep session data in memory and persist at controlled points.
- Shapecasts release: https://devforum.roblox.com/t/introducing-shapecasts/2320655 — swept volume queries help with fast projectiles and character controller ground detection; choose cast type and initial-overlap handling from current API behavior.
- MicroProfiler memory updates: https://devforum.roblox.com/t/introducing-microprofiler-memory-profiling-flame-graphs-diffs-and-much-more/3226910 — memory views, allocations and flame graphs can reveal transient allocation pressure; confirm current tooling in Studio.
- Animation deprecation notice: https://devforum.roblox.com/t/deprecating-loadanimation-on-humanoid-and-animationcontroller/857129 — deprecated humanoid/controller loading proxies may break expected replication. New code uses Animator and old calls are migration targets only.
- Unified Lighting release: https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512 — migration maps older lighting configuration to the newer lighting style settings; inspect a project's visual baseline after conversion.
- Mover-constraint updates: https://devforum.roblox.com/t/exciting-physics-engine-usability-improvements/2693642 — axis-specific force options were added to mover constraints; verify current class/property docs before applying.
- Studio network simulation: https://devforum.roblox.com/t/expanding-network-simulation-in-studio/4665487 — Studio simulation supports latency, jitter and packet loss scenarios for network-sensitive feature tests.

Pathfinding and particle flipbook threads surfaced in the search sweep but did not provide sufficiently verified, general fixes from the captured content. Their per-skill notes retain that research gap.
