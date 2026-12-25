---
name: blazium-2d-movement
pack: engine
---

# blazium-2d-movement

Engine baseline: **Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`)**. Use APIs that exist on `blazium_4.8`.

## Why

Platformer/top-down controllers are the default first game. Agents mix `MOTION_MODE_GROUNDED` with top-down walkers and treat coyote as an engine flag.

## What

`CharacterBody2D` + `move_and_slide()`, `MOTION_MODE_GROUNDED` (gravity + coyote float + `floor_snap_length`) vs `MOTION_MODE_FLOATING` (`Input.get_vector`, no gravity). Starter: `assets/player_body_2d.gd`. Verify with Autowork `simulate(..., SIMULATE_PHYSICS)`.

**Non-goals:** Do not own tilemaps, physics layer setup, InputMap bindings, or genre composition.

## How

1. Inspect project version (4.8.x / 0.8.x). Use APIs that exist on `blazium_4.8`.
2. Choose grounded vs floating and state the assumption.
3. Prefer JustAMCP `physics_tools` / `input_tools` when the editor MCP is connected.
4. Set velocity in `_physics_process`; call `move_and_slide()`.
5. Verify with Autowork or play-mode MCP, not screenshots alone.

Engine / module path: `Godot CharacterBody2D (4.8.x)`.

## Reasoning

Godot-parity skill, Blazium-pinned, with JustAMCP handoff. Distinct so the router can load one engine surface at a time. Genre kits compose this pin — they do not rewrite it.

## Sources

- Blazium: Godot CharacterBody2D (4.8.x)
- Asset: skills/blazium-2d-movement/assets/player_body_2d.gd
- Docs: https://docs.blazium.app

## Limits

Do not invent classes, flags, or CLI verbs. Pin Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`). Prefer JustAMCP, Autowork, or `blazium-cli` over unverified editor clicks. Grok `code_execution` is not a physics stepper.

## Related skills

- `blazium-physics` — adjacent
- `blazium-tilemap` — adjacent
- `blazium-input` — adjacent
- `blazium-autowork` — adjacent
- `blazium-genre-platformer` — adjacent
- `blazium-game-feel` — adjacent
