---
name: blazium-acp
description: >
  Configures and operates Blazium Agent Client Protocol (ACP) workflows:
  blazium-cli acp proxy for ACP IDEs (Zed, JetBrains, Neovim, VS Code, Blazium
  Editor JustAACP dock) and blazium-cli acp run / agent for headless CI
  automation and autowork fix loops. Use when setting up ACP agents, modes,
  slash commands, or workspace-confined headless runs. Do not use for plain
  MCP setup without ACP (blazium-mcp) or raw HTTP /v1 remote control
  (blazium-cli-remote).
---

# Blazium ACP (Agent Client Protocol)

Operate Blazium projects over the **Agent Client Protocol (ACP)** from external
ACP IDEs, the native Blazium Editor **Agent** dock (`modules/justaacp`), or
headless CI runners (`blazium-cli acp run` / `blazium-cli agent`).

Baseline: **Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`)** and **4.3**.

## When to use

- Use when wiring an ACP IDE (Zed, JetBrains, Neovim, VS Code, Blazium Editor)
  to an ACP agent (`claude`, `codex`, `opencode`, `gemini`, or custom) with
  automatic Blazium Code-Mode MCP injection.
- Use when running headless CI or `--autowork` verification/fix loops through
  `blazium-cli acp run` or `blazium-cli agent`.
- Use when enforcing `verify` / `readonly` modes, symlink-safe `fs/*`
  confinement, or `execve`-safe `terminal/*` env filtering.

**When not to use:** direct MCP setup without ACP → `blazium-mcp`. Running
editor HTTP `/v1` scripting → `blazium-cli-remote`. Authoring Autowork suites
→ `blazium-autowork`.

## Workflow

For Claude, install the current adapter with `npm install -g @agentclientprotocol/claude-agent-acp`. Its executable is `claude-agent-acp`. Use the explicit proxy command below if an older CLI preset still looks for the retired adapter.

1. **Diagnose.** Run `blazium-cli doctor --json` to verify editors, ACP preset
   binaries on PATH, skill drift, and live JustAMCP reachability.
2. **Configure IDE (optional).** Wire an ACP IDE to `blazium-cli acp proxy`:
   ```bash
   blazium-cli skill acp-setup --ide zed --agent claude --scope project --json
   ```
3. **Run transparent ACP proxy (IDE → Proxy → Agent).**
   ```bash
   blazium-cli acp proxy -- claude-agent-acp
   ```
   The proxy automatically injects `blazium` (`blazium-cli mcp`) and live
   `justamcp-http` into `session/new.mcpServers`, advertises Blazium modes
   (`code`, `architect`, `ask`, `verify`, `readonly`) and slash commands
   (`/start`, `/help`, `/setup-blazium`, `/agent/*`), and blocks writes when
   switched to `verify` or `readonly`.
4. **Run headless ACP agent / CI Autowork loop.**
   ```bash
   blazium-cli acp run --preset claude --mode verify --policy read-only "Inspect open errors"
   blazium-cli agent --preset codex --autowork --check-cmd "blazium-cli doctor --no-ping" --max-iters 3 "Fix shader build errors"
   ```
5. **Native Blazium Editor Agent Dock (`modules/justaacp`).**
   Open **Blazium → Agent** in the editor. Unsaved `ScriptEditor` buffers are
   served to `fs/read_text_file`, `fs/write_text_file` integrates with
   `EditorUndoRedoManager`, and live `JustAMCPServer` + `blazium-cli mcp` are
   injected automatically on `session/new`.

## Security invariants

| Control | Guarantee |
|---------|-----------|
| `fs/read_text_file`, `fs/write_text_file` | Canonical symlink-safe confinement inside workspace root |
| High-risk paths | `.git/hooks/*`, `.mcp.json`, `project.godot`, `export_presets.cfg` gated under `auto-safe` |
| `terminal/create` | Direct `execve` (no shell interpolation) + dangerous env stripping (`LD_*`, `DYLD_*`, `NODE_OPTIONS`, `PYTHONPATH`, etc.) |
| Modes `verify` / `readonly` | Block `fs/write_text_file`, `terminal/create`, and mutating permissions |

## Presets & Manifest

- List presets: `blazium-cli acp presets --format table`
- Inspect effective modes & slash commands: `blazium-cli acp manifest --json`
- Regenerate manifest from subagent roster: `blazium-subagents/scripts/gen_acp_manifest.py`

## Related skills

- `blazium-mcp` — Code-Mode MCP (`blazium-cli mcp`) and direct JustAMCP `:6506`
- `blazium-cli` — CLI verbs, `doctor`, and 11-agent `skill` installer
- `blazium-verify` — falsifiable verification verdicts
