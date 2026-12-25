---
name: blazium-genre-fps-shooter
pack: growth
---

# blazium-genre-fps-shooter

Engine baseline: **Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`)**. Use APIs that exist on `blazium_4.8`.

## Why

Genre on-ramp so agents compose engine pack skills instead of inventing a fps-shooter framework.

## What

Compose pinned Blazium skills: 3d, input, physics, navigation, multiplayer-core.

**Non-goals:** Do not fork a studio-clone skill pack.

## How

1. Compose the pinned Blazium skills (4.8.x APIs).
2. Verify with Autowork.

## Reasoning

Compositional. Exists so the router can load a genre without 73 studio skills.

## Sources

- Pinned skills: 3d, input, physics, navigation, multiplayer-core

## Limits

Do not invent classes, flags, or CLI verbs. Pin Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`). Prefer JustAMCP, Autowork, or `blazium-cli` over unverified editor clicks.

## Related skills

- `blazium-3d` — pin
- `blazium-input` — pin
- `blazium-physics` — pin
- `blazium-navigation` — pin
