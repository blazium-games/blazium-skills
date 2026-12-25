# Grok host — blazium-skills

How Grok should load and use this catalog. Same files as Claude, Cursor, and
Codex. No invented marketplace schema.

Baseline: **Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`)**. GDScript-first. Do not apply
non-`blazium_4.8` APIs. Do not invent JustAMCP tools, `blazium-cli` verbs, or
classes.

Open [Grok setup](https://docs.blazium.games/docs/connectors#grok) for hosted OAuth and the [editor configuration](https://blazium.app/connectors#grok) for local projects. Keep your editor token in Grok’s private environment.

## Community

- Official website: [https://blazium.app/](https://blazium.app/)
- IndieDB blog: [https://www.indiedb.com/engines/blazium-engine](https://www.indiedb.com/engines/blazium-engine)
- Official community: [Blazium Discord](https://discord.gg/sZaf9KYzDp)

## Install

Register the engine catalog and inspect the available packs in Grok.

```sh
grok plugin marketplace add blazium-games/blazium-skills
grok plugin marketplace list
```

From a checkout, validate and install the full engine pack directly.

```sh
grok plugin validate ./plugins/blazium
grok plugin install ./plugins/blazium
```

The repository includes the skills themselves. Review the plugin before enabling it. Configure the local editor MCP separately if the task needs a live project.

## First session

1. Read `skills/blazium-router/SKILL.md`.
2. Detect `project.blazium` (or `project.godot` with `blazium/` keys) before
   treating the tree as stock Godot.
3. Load **router + at most two** domain `SKILL.md` files. Do not dump the
   catalog into context.
4. Prefer evidence from Autowork, JustAMCP, or `blazium-cli --json` over a
   screenshot of a dock.

## Tool mapping (Grok → Blazium)

Use Grok tools to inspect and edit. Use Blazium surfaces to mutate the running
editor or game. Never mix ports.

| Job | Grok tool | Blazium surface |
|-----|-----------|-----------------|
| Read `project.blazium`, scripts, scenes | `read_file` | — |
| Search the tree | `bash` (`rg`, `find`) | — |
| Patch a `.gd` / `.tscn` / `.tres` | `edit_file` / `write_file` | JustAMCP `script_tools` when `:6506` is connected |
| Run Autowork / CLI | `bash` | `blazium --headless --aw-dir=…` or `blazium-cli remote` on **6508** |
| Editor catalog | connected MCP / HTTP | JustAMCP `http://127.0.0.1:6506/mcp` |
| Game tools | connected MCP / HTTP | `res://mcp` on **6507** |
| Hub remote | `bash` / HTTP | Hub **39218** |
| Docs / module XML | `browse_page`, `web_search` | `https://docs.blazium.app` or `https://cdn.blazium.app` only |
| GitHub export / PR / Actions | GitHub connected tools | `blazium-ci-export`, `blazium-ci-watch` |

If JustAMCP is not connected, edit files with Grok tools and verify headless
(`blazium --headless` or Autowork). Do not pretend an MCP tool ran.

Grok `code_execution`, chat Python, `web_search`, and dock screenshots are
**not** Blazium evidence. Quote Autowork JSON, CLI `--json`, or an MCP tool
result.

## Four surfaces (never mix)

| Surface | Default | Skill |
|---------|---------|-------|
| Editor JustAMCP | `:6506/mcp` | `blazium-mcp` |
| Game JustAMCP | `:6507/mcp` | `blazium-game-mcp` |
| remote_control | HTTP `/v1` `:6508` | `blazium-cli-remote` |
| Hub remote | `:39218` | `blazium-hub` |

Games cloud is `https://mcp.blazium.games/developer` (`blazium-games-mcp`).
`blazium://open?path=` is the OS/CLI protocol. `blazium://scene/…` is a
JustAMCP resource. They are not the same.

## Description field (routing)

Grok decides whether to open a skill from the frontmatter `description`.
Keep it dense:

- Concrete outcome
- Trigger nouns (files, APIs, ports, symptoms)
- Hard negatives (`Do not use for …`)

Optional Grok keys: `when-to-use`, `metadata.short-description`.
Thin descriptions miss. Host-specific browser harnesses do not belong here.

## Workflow every skill already encodes

1. **Inspect.** Version pin, existing files, current conventions.
2. **Choose.** Smallest `blazium_4.8`-safe approach. State assumptions.
3. **Implement.** Project patterns. No invented APIs.
4. **Verify.** Autowork, JustAMCP, or CLI `--json`.
5. **Handoff.** Changed files, evidence, caveats, next skill.

## Output contract

When Grok finishes a Blazium task, report:

- Skills loaded
- Files changed
- Surface used (or "files only — MCP off")
- Evidence (command + result, or `INCONCLUSIVE`)
- Next skill or agent

## Quality bar

- Pin **0.8.x / 4.8.x**. Use APIs that exist on `blazium_4.8`.
- Skills own verbs. Do not invent `blazium-cli hub install`.
- Catalogs live in `SPEC.md` / `references/`. Keep `SKILL.md` under ~500 lines.
- Official docs links only: `https://docs.blazium.app` or `https://cdn.blazium.app`.

See [GETTING-STARTED.md](GETTING-STARTED.md) and [CONTRIBUTING.md](CONTRIBUTING.md).
