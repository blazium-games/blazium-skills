<p align="center">
  <img src="media/banner.png" alt="Blazium Skills: teach your AI assistant the Blazium engine" width="100%">
</p>

<p align="center">
  <a href="https://www.npmjs.com/package/@blazium-engine/skills">npm</a> ·
  <a href="GETTING-STARTED.md">Getting started</a> ·
  <a href="#every-skill">Every skill</a> ·
  <a href="https://github.com/blazium-games/blazium-subagents">Blazium Subagents</a> ·
  <a href="https://blazium.app/ai-agents">Website</a> ·
  <a href="https://blazium.app/chat">Discord</a>
</p>

# Blazium Skills

Blazium Skills teaches AI coding assistants how to work with Blazium Engine, Blazium's own free, open-source, MIT-licensed game engine. A skill is a short, tested guide that an assistant reads before it acts. It covers what to do, which commands and APIs to use, and when to use a different skill instead. With them, **Claude Code, Cursor, Codex and Grok** write GDScript, drive the editor through its MCP server, run Autowork tests, export, and publish using the APIs that actually exist on `blazium_4.8`, instead of guessing from older Godot docs.

There are **114 skills in 7 topic packs**, plus a `blazium` bundle that has them all. A router skill picks the few a task needs, so your assistant doesn't load all of them. Baseline: **Blazium 0.8.x (branch `blazium_4.8`)**. MIT licensed.

<p align="center">
  <img src="media/skills-tour.gif" alt="Validating the packs, running the trigger evals and reading the router skill" width="100%">
</p>

<sub>A real terminal session in this repo: rebuilding and validating the 8 plugin packs, checking every code example, running the trigger evals that make sure each request reaches the right skill, and reading the router. <a href="media/skills-tour.mp4">MP4 version</a>.</sub>

## How it works

![How Blazium skills work](media/how-it-works.png)

1. You ask your AI tool for something in a Blazium project.
2. **`blazium-router`** checks for `project.blazium` (Blazium before Godot), works out what kind of task it is, and names the skills to read.
3. Each skill is two files. **`SKILL.md`** says what to do, step by step, and when not to use the skill. **`SPEC.md`** is the API reference behind it.
4. Skills point at real tools: the editor's MCP server (JustAMCP), Autowork tests, `blazium-cli`, Hub and Blazium Games. They don't tell the assistant to click around the editor and hope.

Want a whole team instead of a single assistant? [Blazium Subagents](https://github.com/blazium-games/blazium-subagents) is a 51-agent studio built on these skills.

## The packs

| Pack | Plugin ID | Skills | What it covers |
|------|-----------|-------:|----------------|
| Infra | `blazium-infra` | 11 | Router, editor MCP, Autowork, verification, ACP, new projects |
| Engine | `blazium-engine` | 25 | GDScript, Luau, C#, scenes, 2D and 3D, physics, UI, animation, shaders, input, networking |
| Live ops | `blazium-live-ops` | 11 | Login, JWT, lobbies, Steam, Discord, ENet and WebRTC, RCON, Blazium Games MCP, crash analytics |
| Ship | `blazium-ship` | 13 | Export (desktop, mobile, web, retro), CI, CLI, Hub, crash reporter, release checklist |
| Content | `blazium-content` | 8 | Asset tags, semantic search, SQLite, GOAP, behavior trees, add-ons, script templates |
| Modules | `blazium-modules` | 9 | `.env`/INI, CSV, in-game HTTP server, Socket.IO, streaming, Xbox, multi-user editor, GIF |
| Growth | `blazium-growth` | 37 | 24 genre guides, saves, dialogue, game feel, accessibility, balance, Steam/itch/Blazium Games publishing, performance |
| Bundle | `blazium` | 114 | All of the above |

## Install

**Claude Code**

```text
/plugin marketplace add blazium-games/blazium-skills
/plugin install blazium@blazium-skills
```

Install a single pack instead with `/plugin install blazium-engine@blazium-skills` (or `blazium-infra`, `blazium-live-ops`, `blazium-ship`, `blazium-content`, `blazium-modules`, `blazium-growth`).

**Cursor:** add `blazium-games/blazium-skills` as a marketplace, then install `blazium` or a topic pack. See the [Cursor plugins reference](https://cursor.com/docs/reference/plugins).

**Codex / ChatGPT**

```bash
codex plugin marketplace add blazium-games/blazium-skills
```

Then open the Plugins Directory and pick **Blazium Skills**.

**Grok** supports `grok plugin marketplace add blazium-games/blazium-skills`. See [GROK.md](GROK.md).

**npm**, to vendor the skills into a repo or your own tooling:

```bash
npm install --save-dev @blazium-engine/skills
```

| Host | Catalog file |
|------|--------------|
| Claude Code | `.claude-plugin/marketplace.json` |
| Cursor | `.cursor-plugin/marketplace.json` |
| Codex | `.agents/plugins/marketplace.json` (`source.path` is relative to the repo root) |

Zip packs for each host are on the CDN: [skills.json](https://cdn.blazium.online/skills/skills.json). Skill packs have their own version number, separate from the 0.8.x engine baseline.

## Client connections

<!-- generated from games_docs/connectors.json -->
[Blazium Engine connectors](https://blazium.app/connectors) use a local editor and a private token. The table describes the CLI profiles. Plugin installation and agent rosters have separate client requirements.

| Local editor | Client setup |
| --- | --- |
| Project MCP | [Claude Code](https://docs.blazium.games/docs/connectors#claude), [Codex CLI](https://docs.blazium.games/docs/connectors#codex), [Cursor](https://docs.blazium.games/docs/connectors#cursor), [VS Code with Copilot](https://docs.blazium.games/docs/connectors#vscode), [GitHub Copilot CLI](https://docs.blazium.games/docs/connectors#copilot), [Grok Build](https://docs.blazium.games/docs/connectors#grok), [Antigravity](https://docs.blazium.games/docs/connectors#antigravity), [OpenCode V2](https://docs.blazium.games/docs/connectors#opencode), [OpenCode V1](https://docs.blazium.games/docs/connectors#opencode-v1), [Devin Desktop and CLI](https://docs.blazium.games/docs/connectors#devin), [Kiro](https://docs.blazium.games/docs/connectors#kiro), [Gemini CLI](https://docs.blazium.games/docs/connectors#gemini), [Zed](https://docs.blazium.games/docs/connectors#zed), [Amp](https://docs.blazium.games/docs/connectors#amp), [Roo Code](https://docs.blazium.games/docs/connectors#roo) |
| User-wide MCP only | [Goose](https://docs.blazium.games/docs/connectors#goose), [Cline CLI](https://docs.blazium.games/docs/connectors#cline), [Hermes Agent](https://docs.blazium.games/docs/connectors#hermes), [OpenClaw](https://docs.blazium.games/docs/connectors#openclaw) |
| ACP presets | [Claude Code](https://docs.blazium.games/docs/connectors#claude), [Codex CLI](https://docs.blazium.games/docs/connectors#codex), [GitHub Copilot CLI](https://docs.blazium.games/docs/connectors#copilot), [Grok Build](https://docs.blazium.games/docs/connectors#grok), [Antigravity](https://docs.blazium.games/docs/connectors#antigravity), [OpenCode V2](https://docs.blazium.games/docs/connectors#opencode), [OpenCode V1](https://docs.blazium.games/docs/connectors#opencode-v1), [Kiro](https://docs.blazium.games/docs/connectors#kiro), [Hermes Agent](https://docs.blazium.games/docs/connectors#hermes), [Gemini CLI](https://docs.blazium.games/docs/connectors#gemini) |

For store pages, builds and libraries, use the separate [Blazium Games connectors](https://docs.blazium.games/docs/connectors).
<!-- end generated connectors -->

## Every skill

Each link opens the skill's `SKILL.md`; **ref** opens its `SPEC.md`.

### Infra

| Skill | Outcome |
|-------|---------|
| [blazium-router](skills/blazium-router/SKILL.md) | Detect Blazium and load the smallest skill set ([ref](skills/blazium-router/SPEC.md)) |
| [blazium-mcp](skills/blazium-mcp/SKILL.md) | Editor JustAMCP on :6506 ([ref](skills/blazium-mcp/SPEC.md)) |
| [blazium-game-mcp](skills/blazium-game-mcp/SKILL.md) | Project `res://mcp` tools ([ref](skills/blazium-game-mcp/SPEC.md)) |
| [blazium-cli-remote](skills/blazium-cli-remote/SKILL.md) | HTTP `/v1` remote_control ([ref](skills/blazium-cli-remote/SPEC.md)) |
| [blazium-autowork](skills/blazium-autowork/SKILL.md) | Native tests ([ref](skills/blazium-autowork/SPEC.md)) |
| [blazium-verify](skills/blazium-verify/SKILL.md) | Evidence verdicts ([ref](skills/blazium-verify/SPEC.md)) |
| [blazium-project-config](skills/blazium-project-config/SKILL.md) | `project.blazium` and settings ([ref](skills/blazium-project-config/SPEC.md)) |
| [blazium-new-project](skills/blazium-new-project/SKILL.md) | Bootstrap a versioned project ([ref](skills/blazium-new-project/SPEC.md)) |
| [blazium-prototype](skills/blazium-prototype/SKILL.md) | One-mechanic vertical slice ([ref](skills/blazium-prototype/SPEC.md)) |
| [blazium-acp](skills/blazium-acp/SKILL.md) | Agent Client Protocol: `blazium-cli acp` proxy and headless runs |

### Engine

| Skill | Outcome |
|-------|---------|
| [blazium-gdscript](skills/blazium-gdscript/SKILL.md) | GDScript 2.0 on 4.8.x ([ref](skills/blazium-gdscript/SPEC.md)) |
| [blazium-luau](skills/blazium-luau/SKILL.md) | First-class Luau ([ref](skills/blazium-luau/SPEC.md)) |
| [blazium-csharp](skills/blazium-csharp/SKILL.md) | C# scripts ([ref](skills/blazium-csharp/SPEC.md)) |
| [blazium-nodes-scenes](skills/blazium-nodes-scenes/SKILL.md) | Scene trees and autoloads ([ref](skills/blazium-nodes-scenes/SPEC.md)) |
| [blazium-signals-groups](skills/blazium-signals-groups/SKILL.md) | Signals and groups ([ref](skills/blazium-signals-groups/SPEC.md)) |
| [blazium-2d-movement](skills/blazium-2d-movement/SKILL.md) | CharacterBody2D movement ([ref](skills/blazium-2d-movement/SPEC.md)) |
| [blazium-tilemap](skills/blazium-tilemap/SKILL.md) | TileMapLayer paint ([ref](skills/blazium-tilemap/SPEC.md)) |
| [blazium-tiled](skills/blazium-tiled/SKILL.md) | Tiled TMX / Tileson import ([ref](skills/blazium-tiled/SPEC.md)) |
| [blazium-physics](skills/blazium-physics/SKILL.md) | Collision layers and raycasts ([ref](skills/blazium-physics/SPEC.md)) |
| [blazium-physics-tuning](skills/blazium-physics-tuning/SKILL.md) | Gravity, friction, damping ([ref](skills/blazium-physics-tuning/SPEC.md)) |
| [blazium-navigation](skills/blazium-navigation/SKILL.md) | Nav bake and agents ([ref](skills/blazium-navigation/SPEC.md)) |
| [blazium-ui](skills/blazium-ui/SKILL.md) | Control / Theme ([ref](skills/blazium-ui/SPEC.md)) |
| [blazium-animation](skills/blazium-animation/SKILL.md) | AnimationPlayer / Tween ([ref](skills/blazium-animation/SPEC.md)) |
| [blazium-shaders](skills/blazium-shaders/SKILL.md) | Text `.gdshader` ([ref](skills/blazium-shaders/SPEC.md)) |
| [blazium-3d](skills/blazium-3d/SKILL.md) | Node3D, cameras, GridMap ([ref](skills/blazium-3d/SPEC.md)) |
| [blazium-environment](skills/blazium-environment/SKILL.md) | WorldEnvironment ([ref](skills/blazium-environment/SPEC.md)) |
| [blazium-resources](skills/blazium-resources/SKILL.md) | Resource / `.tres` ([ref](skills/blazium-resources/SPEC.md)) |
| [blazium-audio](skills/blazium-audio/SKILL.md) | Buses and players ([ref](skills/blazium-audio/SPEC.md)) |
| [blazium-input](skills/blazium-input/SKILL.md) | InputMap / rebind ([ref](skills/blazium-input/SPEC.md)) |
| [blazium-sprites](skills/blazium-sprites/SKILL.md) | AtlasTexture / SpriteFrames ([ref](skills/blazium-sprites/SPEC.md)) |
| [blazium-pixel-perfect](skills/blazium-pixel-perfect/SKILL.md) | Pixel camera snap ([ref](skills/blazium-pixel-perfect/SPEC.md)) |
| [blazium-camera](skills/blazium-camera/SKILL.md) | Follow, orbit, and bounds ([ref](skills/blazium-camera/SPEC.md)) |
| [blazium-gdextension](skills/blazium-gdextension/SKILL.md) | godot-cpp after a profile |
| [blazium-localization](skills/blazium-localization/SKILL.md) | `tr()` and locales ([ref](skills/blazium-localization/SPEC.md)) |
| [blazium-multiplayer-core](skills/blazium-multiplayer-core/SKILL.md) | `@rpc` / ENet / synchronizer ([ref](skills/blazium-multiplayer-core/SPEC.md)) |

### Live ops

| Skill | Outcome |
|-------|---------|
| [blazium-services](skills/blazium-services/SKILL.md) | Login / OAuth ([ref](skills/blazium-services/SPEC.md)) |
| [blazium-jwt](skills/blazium-jwt/SKILL.md) | JWT encode / decode / validate ([ref](skills/blazium-jwt/SPEC.md)) |
| [blazium-lobby](skills/blazium-lobby/SKILL.md) | Lobby rooms ([ref](skills/blazium-lobby/SPEC.md)) |
| [blazium-enet-webrtc](skills/blazium-enet-webrtc/SKILL.md) | ENet over WebRTC ([ref](skills/blazium-enet-webrtc/SPEC.md)) |
| [blazium-enet-server](skills/blazium-enet-server/SKILL.md) | Dedicated ENet ([ref](skills/blazium-enet-server/SPEC.md)) |
| [blazium-rcon](skills/blazium-rcon/SKILL.md) | Source / BattlEye RCON ([ref](skills/blazium-rcon/SPEC.md)) |
| [blazium-steam](skills/blazium-steam/SKILL.md) | Native Steamworks runtime ([ref](skills/blazium-steam/SPEC.md)) |
| [blazium-discord](skills/blazium-discord/SKILL.md) | Discord Social SDK / Embedded ([ref](skills/blazium-discord/SPEC.md)) |
| [blazium-games-mcp](skills/blazium-games-mcp/SKILL.md) | Store / deploy / cloud crashes ([ref](skills/blazium-games-mcp/SPEC.md)) |
| [blazium-crash-analytics](skills/blazium-crash-analytics/SKILL.md) | Analytics and CrashReporter ([ref](skills/blazium-crash-analytics/SPEC.md)) |
| [blazium-example-analytics-server](skills/blazium-example-analytics-server/SKILL.md) | Self-hosted `/v1/events` ingest ([ref](skills/blazium-example-analytics-server/SPEC.md)) |

### Ship

| Skill | Outcome |
|-------|---------|
| [blazium-export](skills/blazium-export/SKILL.md) | Desktop / mobile export ([ref](skills/blazium-export/SPEC.md)) |
| [blazium-export-web](skills/blazium-export-web/SKILL.md) | Web / Playables / Discord host ([ref](skills/blazium-export-web/SPEC.md)) |
| [blazium-toolchain](skills/blazium-toolchain/SKILL.md) | Retro toolchain ISO ([ref](skills/blazium-toolchain/SPEC.md)) |
| [blazium-specialty-export](skills/blazium-specialty-export/SKILL.md) | Wallpaper / screensaver / DVD ([ref](skills/blazium-specialty-export/SPEC.md)) |
| [blazium-ci-export](skills/blazium-ci-export/SKILL.md) | GitHub Actions export ([ref](skills/blazium-ci-export/SPEC.md)) |
| [blazium-ci-watch](skills/blazium-ci-watch/SKILL.md) | First failing CI job ([ref](skills/blazium-ci-watch/SPEC.md)) |
| [blazium-cli](skills/blazium-cli/SKILL.md) | Install editors and products ([ref](skills/blazium-cli/SPEC.md)) |
| [blazium-hub](skills/blazium-hub/SKILL.md) | Desktop Hub ([ref](skills/blazium-hub/SPEC.md)) |
| [blazium-crash-reporter](skills/blazium-crash-reporter/SKILL.md) | Official crash sidecar ([ref](skills/blazium-crash-reporter/SPEC.md)) |
| [blazium-example-crash-server](skills/blazium-example-crash-server/SKILL.md) | Self-hosted crash ingest ([ref](skills/blazium-example-crash-server/SPEC.md)) |
| [blazium-example-crash-sidecar](skills/blazium-example-crash-sidecar/SKILL.md) | Fork crash consent UI ([ref](skills/blazium-example-crash-sidecar/SPEC.md)) |
| [blazium-coldstorage](skills/blazium-coldstorage/SKILL.md) | Editor VCS sidecar ([ref](skills/blazium-coldstorage/SPEC.md)) |
| [blazium-release-checklist](skills/blazium-release-checklist/SKILL.md) | Launch and patch gates ([ref](skills/blazium-release-checklist/SPEC.md)) |

### Content

| Skill | Outcome |
|-------|---------|
| [blazium-asset-tags](skills/blazium-asset-tags/SKILL.md) | Asset tag dictionary ([ref](skills/blazium-asset-tags/SPEC.md)) |
| [blazium-semantic-search](skills/blazium-semantic-search/SKILL.md) | Similar-asset search ([ref](skills/blazium-semantic-search/SPEC.md)) |
| [blazium-sqlite](skills/blazium-sqlite/SKILL.md) | Embedded SQL ([ref](skills/blazium-sqlite/SPEC.md)) |
| [blazium-goap](skills/blazium-goap/SKILL.md) | Native GOAP planner ([ref](skills/blazium-goap/SPEC.md)) |
| [blazium-behavior](skills/blazium-behavior/SKILL.md) | Behavior-tree tick and utility scores ([ref](skills/blazium-behavior/SPEC.md)) |
| [blazium-assets](skills/blazium-assets/SKILL.md) | Import filter and nine-patch margins ([ref](skills/blazium-assets/SPEC.md)) |
| [blazium-addons](skills/blazium-addons/SKILL.md) | addons / AssetLib ([ref](skills/blazium-addons/SPEC.md)) |
| [blazium-gdscript-templates](skills/blazium-gdscript-templates/SKILL.md) | Official script templates ([ref](skills/blazium-gdscript-templates/SPEC.md)) |

### Modules

| Skill | Outcome |
|-------|---------|
| [blazium-config](skills/blazium-config/SKILL.md) | `.env` / `.ini` / ENV ([ref](skills/blazium-config/SPEC.md)) |
| [blazium-csv](skills/blazium-csv/SKILL.md) | CSV / DSV tables ([ref](skills/blazium-csv/SPEC.md)) |
| [blazium-httpserver](skills/blazium-httpserver/SKILL.md) | In-game REST / SSE ([ref](skills/blazium-httpserver/SPEC.md)) |
| [blazium-socketio](skills/blazium-socketio/SKILL.md) | Socket.IO client ([ref](skills/blazium-socketio/SPEC.md)) |
| [blazium-streaming](skills/blazium-streaming/SKILL.md) | Twitch / Kick / OBS ([ref](skills/blazium-streaming/SPEC.md)) |
| [blazium-xbox](skills/blazium-xbox/SKILL.md) | Xbox GDK, opt-in ([ref](skills/blazium-xbox/SPEC.md)) |
| [blazium-multiuser-editor](skills/blazium-multiuser-editor/SKILL.md) | Collaborative editor ([ref](skills/blazium-multiuser-editor/SPEC.md)) |
| [blazium-clicker](skills/blazium-clicker/SKILL.md) | BlaziumBigNum idle ([ref](skills/blazium-clicker/SPEC.md)) |
| [blazium-gif](skills/blazium-gif/SKILL.md) | GIF import / record ([ref](skills/blazium-gif/SPEC.md)) |

### Growth

| Skill | Outcome |
|-------|---------|
| [blazium-save-systems](skills/blazium-save-systems/SKILL.md) | Versioned `user://` slots ([ref](skills/blazium-save-systems/SPEC.md)) |
| [blazium-dialogue](skills/blazium-dialogue/SKILL.md) | Data-driven talk graph ([ref](skills/blazium-dialogue/SPEC.md)) |
| [blazium-game-feel](skills/blazium-game-feel/SKILL.md) | Tween / camera punch juice ([ref](skills/blazium-game-feel/SPEC.md)) |
| [blazium-procedural](skills/blazium-procedural/SKILL.md) | Seeded noise, rooms, and loot ([ref](skills/blazium-procedural/SPEC.md)) |
| [blazium-level-design](skills/blazium-level-design/SKILL.md) | Beat map and spatial metrics ([ref](skills/blazium-level-design/SPEC.md)) |
| [blazium-playtest](skills/blazium-playtest/SKILL.md) | Session note and one regression ([ref](skills/blazium-playtest/SPEC.md)) |
| [blazium-visual-proof](skills/blazium-visual-proof/SKILL.md) | Same camera, before and after screenshots, then compare |
| [blazium-balance](skills/blazium-balance/SKILL.md) | Economy and combat tables ([ref](skills/blazium-balance/SPEC.md)) |
| [blazium-accessibility](skills/blazium-accessibility/SKILL.md) | Remaps, font scale, `tr()` ([ref](skills/blazium-accessibility/SPEC.md)) |
| [blazium-genre-platformer](skills/blazium-genre-platformer/SKILL.md) | Side-scroll jump composition ([ref](skills/blazium-genre-platformer/SPEC.md)) |
| [blazium-genre-roguelike](skills/blazium-genre-roguelike/SKILL.md) | Roguelike composition ([ref](skills/blazium-genre-roguelike/SPEC.md)) |
| [blazium-genre-rpg](skills/blazium-genre-rpg/SKILL.md) | RPG composition ([ref](skills/blazium-genre-rpg/SPEC.md)) |
| [blazium-genre-fps-shooter](skills/blazium-genre-fps-shooter/SKILL.md) | FPS composition ([ref](skills/blazium-genre-fps-shooter/SPEC.md)) |
| [blazium-genre-tower-defense](skills/blazium-genre-tower-defense/SKILL.md) | Tower-defense composition ([ref](skills/blazium-genre-tower-defense/SPEC.md)) |
| [blazium-genre-card-game](skills/blazium-genre-card-game/SKILL.md) | Card-game composition ([ref](skills/blazium-genre-card-game/SPEC.md)) |
| [blazium-genre-visual-novel](skills/blazium-genre-visual-novel/SKILL.md) | Visual-novel composition ([ref](skills/blazium-genre-visual-novel/SPEC.md)) |
| [blazium-genre-survival-crafting](skills/blazium-genre-survival-crafting/SKILL.md) | Survival-crafting composition ([ref](skills/blazium-genre-survival-crafting/SPEC.md)) |
| [blazium-genre-puzzle](skills/blazium-genre-puzzle/SKILL.md) | Puzzle composition ([ref](skills/blazium-genre-puzzle/SPEC.md)) |
| [blazium-genre-idle](skills/blazium-genre-idle/SKILL.md) | Idle / incremental composition |
| [blazium-genre-fighting](skills/blazium-genre-fighting/SKILL.md) | Fighting composition |
| [blazium-genre-horror](skills/blazium-genre-horror/SKILL.md) | Horror composition |
| [blazium-genre-racing](skills/blazium-genre-racing/SKILL.md) | Racing composition |
| [blazium-genre-rhythm](skills/blazium-genre-rhythm/SKILL.md) | Rhythm composition |
| [blazium-genre-rts](skills/blazium-genre-rts/SKILL.md) | RTS composition |
| [blazium-genre-stealth](skills/blazium-genre-stealth/SKILL.md) | Stealth composition |
| [blazium-genre-moba](skills/blazium-genre-moba/SKILL.md) | MOBA composition |
| [blazium-genre-battle-royale](skills/blazium-genre-battle-royale/SKILL.md) | Battle royale composition |
| [blazium-genre-educational](skills/blazium-genre-educational/SKILL.md) | Educational composition |
| [blazium-genre-romance](skills/blazium-genre-romance/SKILL.md) | Romance composition |
| [blazium-genre-sports](skills/blazium-genre-sports/SKILL.md) | Sports composition |
| [blazium-genre-simulation](skills/blazium-genre-simulation/SKILL.md) | Simulation composition |
| [blazium-genre-open-world](skills/blazium-genre-open-world/SKILL.md) | Open world composition |
| [blazium-genre-flight](skills/blazium-genre-flight/SKILL.md) | Flight composition |
| [blazium-version-migration](skills/blazium-version-migration/SKILL.md) | Godot 4.x hop onto the 4.8 line |
| [blazium-steam-publish](skills/blazium-steam-publish/SKILL.md) | SteamPipe / steamcmd ([ref](skills/blazium-steam-publish/SPEC.md)) |
| [blazium-itch-publish](skills/blazium-itch-publish/SKILL.md) | itch butler ([ref](skills/blazium-itch-publish/SPEC.md)) |
| [blazium-games-publish](skills/blazium-games-publish/SKILL.md) | blazium.games store page ([ref](skills/blazium-games-publish/SPEC.md)) |
| [blazium-performance](skills/blazium-performance/SKILL.md) | JustAMCP profiling ([ref](skills/blazium-performance/SPEC.md)) |

## For contributors

Each pack includes a portable copy of its skills so a GitHub installation works immediately. To update the catalog, edit the source skills, regenerate the folders and commit the refreshed copies.

```bash
python scripts/sync-plugin-packs.py
python scripts/validate-plugin-packs.py
python scripts/validate-skill-examples.py
python evals/smoke/check_triggers.py
```

To add a skill, start from [templates/SKILL.template.md](templates/SKILL.template.md) and [templates/SPEC.template.md](templates/SPEC.template.md), then follow [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: [SECURITY.md](SECURITY.md).

## Part of Blazium

### Blazium Engine

[Blazium Engine](https://blazium.app) is Blazium's own free, open-source, MIT-licensed game engine. The editor and the tools in the table below belong to it. `blazium-cli` installs editors, manages projects, remote-controls a running editor, and deploys to Steam and itch.io. Two lines ship: `blazium-dev` (Godot 4.3+ APIs) and `blazium_4.8` (Godot 4.8+ APIs). Hub, the crash reporter, skills, and subagents track `blazium_4.8`.

### Blazium Games

[Blazium Games](https://blazium.games) is a separate store, operated by Divine Games, Inc. It is the platform for playing and publishing games, applications, mods, and assets. A game on that store does not have to be made with the Blazium engine, and the engine does not require that store. `chauffeur` is the only upload tool for Blazium Games. Docs are at [docs.blazium.games](https://docs.blazium.games).

### Community

- Official website: [https://blazium.app/](https://blazium.app/)
- IndieDB blog: [https://www.indiedb.com/engines/blazium-engine](https://www.indiedb.com/engines/blazium-engine)
- Official community: [Discord](https://blazium.app/chat)
- Docs: [docs.blazium.app](https://docs.blazium.app)

### Ecosystem

| Product | Role | Release |
|---------|------|---------|
| [Engine](https://github.com/blazium-games/blazium) | The editor. Two lines: `blazium-dev` (Godot 4.3+ APIs) and `blazium_4.8` (Godot 4.8+ APIs). Hub, crash reporter, skills, and subagents track `blazium_4.8`. | [blazium.app/download](https://blazium.app/download) |
| [CLI](https://github.com/blazium-games/blazium-cli) | Install editors, projects, remote control, Steam and itch.io deploy. Not the Games uploader. | Linux and Windows, x86_64 and x86_32. Catalog: [cli.json](https://cdn.blazium.app/cli/cli.json) |
| [Starters](https://github.com/blazium-games/blazium-templates) | Project starters the CLI and Hub can download. Each catalog entry includes the GitHub URL for a clone. Export templates stay on `blazium-cli templates`. | Catalog: [starters.json](https://cdn.blazium.app/starters/starters.json) |
| [Hub](https://github.com/blazium-games/blazium-hub) | Desktop companion; installers bundle the CLI. Engine builds track `blazium_4.8`. | Linux and Windows, x86_64 and x86_32. |
| [Crash reporter](https://github.com/blazium-games/blazium_crash_reporter) | Sidecar UI for engine and Hub crash reports. Engine builds track `blazium_4.8`. | Linux and Windows, x86_64 and x86_32. Catalog: [crash_reporter.json](https://cdn.blazium.app/crash_reporter/crash_reporter.json) |
| [Toolchain](https://github.com/blazium-games/blazium-toolchain) | PS1, PS2, N64, and Interactive DVD. `ps3` and `ps4` are reserved and do not ship. | Linux and Windows, x86_64 and x86_32. Catalog: [toolchain.json](https://cdn.blazium.app/toolchain/toolchain.json) |
| [Skills](https://github.com/blazium-games/blazium-skills) | Agent skill packs for Claude, Cursor, Codex, and Grok. Own semver, separate from the 0.8.x API baseline. | Catalog: [skills.json](https://cdn.blazium.online/skills/skills.json) |
| [Subagents](https://github.com/blazium-games/blazium-subagents) | Studio roster that loads those skills. Own semver. | Catalog: [subagents.json](https://cdn.blazium.online/subagents/subagents.json) |
| [Blazium Games](https://blazium.games) | Separate store. Upload with chauffeur, not with these tools. | Site [blazium.games](https://blazium.games), docs [docs.blazium.games](https://docs.blazium.games). |

How this engine differs from Godot, Redot, Unity, and Unreal is in the [engine README](https://github.com/blazium-games/blazium).

## License

MIT. See [LICENSE](LICENSE).
