# Blazium Code-Mode MCP & Dynamic Tool Adapter Reference

`blazium-cli mcp` runs a pure-Go stdio Model Context Protocol (MCP) server
backed by an embedded `goja` JavaScript runtime. Instead of dumping hundreds of
raw engine tool schemas into the LLM context window, it exposes **exactly 3
tools**:

| Tool | Purpose | Read-Only |
|------|---------|-----------|
| `blazium_search` | Search the Blazium tool catalog offline (cached) or live by keyword, namespace, or read-only filter | Yes |
| `blazium_inspect` | Return exact JSON input schema, annotations, and JS call signature (`blazium.<ns>.<method>`) | Yes |
| `blazium_execute` | Execute a JavaScript program with `blazium.<ns>.<method>(args)` and `blazium.call(name, args)` | Follows `--read-only` |

## Lazy Connection, Offline Cache & Safe Retry

- Startup never blocks when the Blazium Editor is closed; `blazium_search` and
  `blazium_inspect` serve from the cached catalog (`mcp-catalog-cache.json`)
  and built-in fallback index.
- On the first tool call in `blazium_execute`, the client lazily initializes
  HTTP Streamable MCP against the deterministically resolved Blazium Editor
  (6-step order: explicit flag → env var → `.blazium/active-instance` → CWD
  match → single live instance → `http://127.0.0.1:6506/mcp`).
- Transient connection drops retry **only** read-only tools (`readOnlyHint=true`);
  mutating tools immediately return `outcome_unknown:` without re-firing.

## JavaScript Code-Mode Examples

```javascript
// Inspect active scene, search for CollisionShape2D nodes, and validate a shader in one turn
const state = blazium.editor.state();
const shapes = blazium.node.find({ class_name: "CollisionShape2D" });
const check = blazium.validate.shader({
  code: "shader_type canvas_item;\nvoid fragment() { COLOR = vec4(1.0); }"
});
return { scene: state.active_scene, shape_count: shapes.nodes?.length ?? 0, shader_ok: check.ok };
```

```javascript
// Interactive debugger workflow via Code-Mode
blazium.debug.breakpointSet({ path: "res://scripts/player.gd", line: 42 });
const status = blazium.debug.status();
return { breakpoints: blazium.debug.breakpointList(), status };
```

## Image Handles & Native MCP `ImageContent`

Inline base64 screenshots returned by editor tools are automatically moved into
a bounded `ImageRegistry` / `ImageStore` (max 128 stored, up to 8 attached per
call) and replaced in JS/text payloads with compact handles:

```json
{ "__blazium_image_id": "img_1_a1b2c3d4e5f6", "mime_type": "image/png", "width": 640, "height": 360, "byte_length": 18432 }
```

The actual binary PNG/JPEG/WebP is emitted alongside the text response as a
native MCP `image` content block so vision-capable hosts inspect pixels without
polluting the JS/text context window.

## Policy & Security Flags

Pass guardrails to `blazium-cli mcp`, `blazium-cli js`, or `blazium-cli acp proxy`:

- `--read-only` — permit only `readOnlyHint=true` tools
- `--no-eval` — block `debug_eval` and runtime expression evaluation
- `--allow-quit` — opt in to `editor_quit` (denied by default)
- `--allow-tool <glob>` / `--deny-tool <glob>` — fine-grained allow/deny globs

## Dynamic Tool Discovery (`GetDynamicTools` / Deferred Tool Loading)

Hosts that load MCP namespaces lazily (for example via `GetDynamicTools` and
`CallDynamicTool`) should:

1. Inspect the `blazium` stdio MCP namespace once to fetch the 3 Code-Mode tool
   schemas (`blazium_search`, `blazium_inspect`, `blazium_execute`).
2. Use `blazium_search` + `blazium_inspect` inside that 3-tool surface instead
   of enumerating 400+ direct HTTP tools.
3. Reserve direct HTTP `:6506/mcp` for hosts without stdio MCP support or when
   a single one-off tool call is needed.

## Supported coding agents and ACP IDEs

Install rendered skills (`--interface mcp|cli|direct`) and surgical MCP configs
(comment-preserving JSONC/TOML) using `blazium-cli skill`:

```bash
blazium-cli skill list --scope project --interface mcp --json
blazium-cli skill install --agent all --scope project --interface mcp --json
blazium-cli skill mcp-setup --agent claude --transport stdio --scope project --json
blazium-cli skill acp-setup --ide zed --agent claude --scope project --json
```

Run `blazium-cli skill list --json` for the agent IDs this CLI version supports
and the files it writes. The [Engine connectors page](https://blazium.app/connectors)
has the setup command for each one.

Supported ACP IDEs: `zed`, `jetbrains`, `neovim`, `vscode`, `blazium`.
