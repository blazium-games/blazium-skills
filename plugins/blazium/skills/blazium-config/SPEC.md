---
name: blazium-config
pack: modules
---

# blazium-config

Engine baseline: **Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`)**. Use APIs that exist on `blazium_4.8`.

## Why

Agents invent `OS.get_environment` / `ConfigFile` when Blazium ships `ENV` and `DotIniFile`.

## What

Load `.env` / `.ini`, bind properties, secrets vs `res://`.

**Non-goals:** Do not commit secrets. Do not replace ProjectSettings.

## How

- `blazium/modules/dotenv/` singleton `ENV`.
- `blazium/modules/dotini/` class `DotIniFile`.
- Override order and user:// vs res://.

## Reasoning

`ENV` and `DotIniFile` are Blazium modules. Agents should use them instead
of inventing `OS.get_environment` wrappers.

## Sources

- `blazium/modules/dotenv/`
- `blazium/modules/dotini/`

## Limits

Do not invent classes, flags, or CLI verbs. Pin Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`). Prefer JustAMCP, Autowork, or `blazium-cli` over unverified editor clicks.

## Related skills

- `blazium-project-config` — ProjectSettings
- `blazium-httpserver` — env for ports/tokens
