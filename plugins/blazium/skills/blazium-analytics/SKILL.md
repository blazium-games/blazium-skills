---
name: blazium-analytics
description: >
  End-to-end game analytics instrumentation joining the local editor JustAMCP
  tools (analytics_status, analytics_configure, analytics_find_events,
  analytics_watch), chauffeur analytics check/codegen, and the Blazium Games
  hosted MCP (list_event_schemas, upsert_event_schema, validate_events,
  list_recent_events, get_event_refusals). Use when adding analytics events to
  a Blazium game, checking misspelled event names before pushing a build,
  generating typed event helpers, or proving events arrive end-to-end.
when-to-use: >
  analytics_status, analytics_configure, analytics_find_events,
  analytics_watch, chauffeur analytics check, chauffeur analytics codegen,
  instrument game analytics, verify events end-to-end
metadata:
  author: blazium-games
  short-description: Instrument, check, watch, and verify game analytics across editor and hosted MCP
---

# Blazium Analytics Workflow

Instrument a game's analytics, catch misspelled event names locally before a
build is pushed, watch recorded events before they leave the machine, and prove
they arrive on Blazium Games. Baseline: **Blazium 0.8.x (built on Godot 4.8.x,
branch `blazium_4.8`)**.

This skill deliberately spans **two separate MCP servers** and one local CLI.
Never confuse which tool belongs on which surface:

| Surface | Endpoint | Role |
|---------|----------|------|
| **Editor JustAMCP** | `http://127.0.0.1:6506/mcp` | Local project status, settings with undo, script scan, local event watch |
| **chauffeur CLI** | local shell (`chauffeur analytics …`) | Offline CI event check (`check`) and typed wrapper generation (`codegen`) |
| **Games cloud MCP** | `https://mcp.blazium.games/developer` | Schema registration, dry-run validation, recent event verification, refusals |

**Privacy boundary:** Editor JustAMCP analytics tools (`analytics_status`,
`analytics_configure`, `analytics_find_events`, `analytics_watch`) and
`chauffeur analytics check` / `codegen` run **100% locally** and never send
project source code or recorded events over the network.

## When to use

- Use when adding analytics to a Blazium project from the editor and proving
  the events are valid and arrive on Blazium Games.
- Use when scanning scripts for unregistered or misspelled event names before
  pushing a build (`analytics_find_events` or `chauffeur analytics check`).
- Use when generating strongly-typed event wrappers (`gdscript`, `csharp`,
  `cpp`, or `ts`) from local schemas and the 14 built-in game events.

**When not to use:** low-level crash sidecar / Breakpad wiring only →
`blazium-crash-analytics` or `blazium-crash-reporter`. Store page copy or
deploy key rotation only → `blazium-games-mcp`. Self-hosted `/v1/events`
collector → `blazium-example-analytics-server`.

## Workflow

1. **Inspect local + cloud state.**
   - On **Editor JustAMCP** (`:6506`): call `blazium_analytics_status` to check
     whether the `Analytics` module or `addons/blazium_games` plugin is present,
     configured `app_id` / `build_id`, consent setting, export template support,
     and local queue size.
   - On **Games cloud MCP** (`https://mcp.blazium.games/developer`): call
     `check_analytics_setup` and `list_event_schemas` for the game `uid` to see
     existing custom definitions and built-in event fields.
2. **Configure project settings & register custom schemas.**
   - Ask the developer before enabling any event that could carry player names,
     chat text, or addresses. Never disable player consent prompts.
   - On **Editor JustAMCP**: call `blazium_analytics_configure` to update
     `application/analytics/*` settings cleanly with editor UndoRedo support.
   - On **Games cloud MCP**: call `upsert_event_schema` (dry-run first, then
     apply) for any custom events beyond the 14 built-in game events
     (`level_start`, `level_complete`, `level_fail`, `item_acquired`,
     `item_used`, `currency_earned`, `currency_spent`, `match_start`,
     `match_end`, `tutorial_step`, `ui_action`, `purchase`, `ad_event`,
     `error_event`). Mirror schemas locally in `analytics.json` (or
     `.blazium-analytics.json`) if the project checks schemas in CI.
3. **Generate typed helpers and instrument gameplay.**
   - Generate typed wrappers locally with `chauffeur`:
     ```bash
     chauffeur analytics codegen --lang gdscript --in analytics.json --out scripts/analytics_events.gd
     ```
     (`--lang` supports `gdscript`, `csharp`, `cpp`, and `ts`.)
   - Wire the generated helpers (or `Analytics.track` / `BlaziumGames.queue_event`)
     into gameplay transitions.
4. **Check for typos & watch events locally before pushing.**
   - On **Editor JustAMCP**: call `blazium_analytics_find_events` to list every
     event call with `file:line` and flag any unregistered or misspelled event
     with its closest match suggestion.
   - In CI / pre-push hook: run `chauffeur analytics check --dir .` (exits 1 if
     any unregistered event exists).
   - Start a local play session (`blazium_editor_play_scene` or `editor_play_main`)
     and call `blazium_analytics_watch` to inspect recorded events as they land
     in the local queue **before** they are flushed over the network.
5. **Verify delivery on Blazium Games.**
   - Run `validate_events` on **Games cloud MCP** with sample payloads if
     debugging schema rules.
   - After an authorized test flush, call `list_recent_events` (filtered by
     event name / build / test run) and `get_event_refusals` on **Games cloud
     MCP** to confirm events arrived with zero refusals.

## Patterns

### Editor MCP tools (`http://127.0.0.1:6506/mcp`)

| Tool | Read-only | Purpose |
|------|-----------|---------|
| `blazium_analytics_status` | Yes | Module/plugin presence, `app_id`/`build_id`, consent, template support, queue size |
| `blazium_analytics_configure` | No (UndoRedo) | Update `application/analytics/*` project settings with undo support |
| `blazium_analytics_find_events` | Yes | Scan project scripts locally for event calls (`file:line`) vs built-in + local schemas |
| `blazium_analytics_watch` | Yes | Stream/poll locally recorded events from the running game or queue before send |

### Local CLI checks and codegen (`chauffeur`)

```bash
# Catch misspelled or unregistered event names locally (exits 1 in CI on mismatch)
chauffeur analytics check --dir . --schemas analytics.json

# Generate strongly-typed helpers for GDScript, C#, C++, or TypeScript
chauffeur analytics codegen --lang gdscript --in analytics.json --out scripts/analytics_events.gd
chauffeur analytics codegen --lang csharp   --in analytics.json --out Scripts/AnalyticsEvents.cs
chauffeur analytics codegen --lang cpp      --in analytics.json --out include/analytics_events.hpp
chauffeur analytics codegen --lang ts       --in analytics.json --out src/analyticsEvents.ts
```

### Hosted Blazium Games MCP (`https://mcp.blazium.games/developer`)

- Read definitions & setup: `list_event_schemas`, `list_event_references`, `check_analytics_setup`
- Dry-run & register schemas: `upsert_event_schema`, `delete_event_schema`, `set_event_references`, `validate_events`
- Verify arrival & diagnose drops: `list_recent_events`, `get_event_refusals`, `get_game_analytics`

## Pitfalls

- **Calling cloud schema tools on `:6506` or editor tools on `mcp.blazium.games`** →
  keep local inspection/config on `:6506` and hosted schema/delivery checks on
  `https://mcp.blazium.games/developer`.
- **Pushing a build with a misspelled event (`levl_complete`)** → always run
  `blazium_analytics_find_events` or `chauffeur analytics check` before pushing.
- **Disabling consent to test events** → keep `require_user_consent` intact;
  use `blazium_analytics_watch` locally before any network send, and explicit
  test opt-in for hosted delivery checks.
- **Only checking `get_game_analytics` funnel totals** → use
  `list_recent_events` and `get_event_refusals` to verify newly registered or
  built-in events immediately after a test run.

## Output contract

- `analytics_status` summary (module/plugin, IDs, consent, template support, queue size)
- Local scan result (`analytics_find_events` / `chauffeur analytics check`: 0 unregistered)
- Local watch proof (`analytics_watch` events recorded before send)
- Hosted proof (`list_recent_events` arrival + `get_event_refusals` empty)

## Related skills

- `blazium-crash-analytics` — in-engine `Analytics` / `CrashReporter` API, consent UI, and baked IDs
- `blazium-games-mcp` — Blazium Games cloud MCP overview (store page, builds, crashes, keys)
- `blazium-mcp` — connecting to the local editor JustAMCP server (`:6506`)
- `blazium-ci-export` — adding `chauffeur analytics check` into CI build pipelines
