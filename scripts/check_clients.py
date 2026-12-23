"""Check locally installed component inventories in fresh profiles, without starting an agent."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
PACKS = ("blazium", "blazium-engine")


def check(home: Path, name: str):
    packs = [pack for pack in CATALOG["plugins"] if pack["name"] == name]
    if len(packs) != 1 or packs[0]["source"] != "./":
        raise RuntimeError(f"{name}: expected one local marketplace entry")
    skills = {Path(folder).name for folder in packs[0]["skills"]}
    if not skills or len(skills) != len(packs[0]["skills"]):
        raise RuntimeError(f"{name}: empty or duplicate skill declarations")
    identifier = name + "@" + CATALOG["name"]
    plugin = ROOT / "plugins" / name
    if not (plugin / "plugin.json").is_file():
        raise RuntimeError(f"{name}: local plugin missing")

    env = {key: os.environ[key] for key in ("PATH", "SystemRoot", "WINDIR", "ComSpec", "PATHEXT")
           if key in os.environ}
    env.update({
        "HOME": str(home), "USERPROFILE": str(home), "APPDATA": str(home / "roaming"),
        "LOCALAPPDATA": str(home / "local"), "XDG_CONFIG_HOME": str(home / ".config"),
        "CLAUDE_CONFIG_DIR": str(home / ".claude"), "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
        "TMPDIR": str(home), "TEMP": str(home), "TMP": str(home), "LANG": "C.UTF-8",
        "CI": "true", "NO_COLOR": "1", "GIT_TERMINAL_PROMPT": "0", "GIT_CONFIG_GLOBAL": os.devnull,
    })

    def run(*cmd):
        return subprocess.run(cmd, cwd=home, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              timeout=90, check=True, encoding="utf-8").stdout

    def inventory(client):
        return json.loads(run(client, "plugin", "list", "--json")) or []

    def installed_path(row, field):
        path = Path(row[field]).resolve(strict=True)
        if not row.get("enabled") or home not in path.parents:
            raise RuntimeError(f"{name}: expected an enabled install under the temporary profile")
        return path

    if any(not row.get("id", "").endswith("@builtin") for row in inventory("claude")) or inventory("agy"):
        raise RuntimeError("Expected isolated plugin profiles")
    run("claude", "plugin", "marketplace", "add", str(ROOT))
    run("claude", "plugin", "install", identifier)
    claude = next(item for item in inventory("claude") if item["id"] == identifier)
    installed_path(claude, "installPath")
    # A topic can cache the entire repository. Count the components Claude actually
    # loads, and require the pinned CLI's explicit zero even when list omits MCP.
    details = run("claude", "plugin", "details", identifier)
    loaded = re.search(r"^[ \t]*Skills \((\d+)\)[ \t]+(.+)$", details, re.MULTILINE)
    if not loaded or int(loaded[1]) != len(skills) or set(loaded[2].split(", ")) != skills:
        raise RuntimeError(f"{name}: Claude skills differ from marketplace ({len(skills)} expected)")
    if claude.get("mcpServers") or not re.search(r"^[ \t]*MCP servers \(0\)[ \t]*$", details, re.MULTILINE):
        raise RuntimeError(f"{name}: Claude did not confirm zero MCP servers")
    print(f"Claude Code / {name}: {len(skills)} skills, 0 MCP servers")

    run("agy", "plugin", "validate", "--strict", str(plugin))
    run("agy", "plugin", "install", str(plugin))
    agy = next(item for item in inventory("agy") if item["name"] == name)
    installed = installed_path(agy, "path")
    counts = json.loads(run("agy", "plugin", "validate", "--strict", "--json", str(installed)))["components"]
    if counts["skills"] != len(skills) or set(agy["skills"]) != skills:
        raise RuntimeError(f"{name}: Antigravity skills differ from marketplace ({len(skills)} expected)")
    if agy.get("mcpServers") or counts["mcpServers"] != 0:
        raise RuntimeError(f"{name}: Antigravity did not confirm zero MCP servers")
    print(f"Antigravity / {name}: {len(skills)} skills, 0 MCP servers")


if __name__ == "__main__":
    for pack in PACKS:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder).resolve(), pack)
