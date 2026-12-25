---
name: blazium-csharp
description: >
  Writes Godot/Blazium C# gameplay (partial classes, Export/Signal, GDScript
  interop) on Blazium 0.8.x. Use when the project already uses .NET/C#.
  AutoworkTest discovery works when MODULE_MONO_ENABLED; no C# assert DSL.
---

# Blazium C#

C# on Blazium is the Godot .NET stack (`blazium/modules/mono/`). Baseline:
**Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`)**. MCP coverage is **thinner** than GDScript
— prefer `script_tools` only when they accept the path; otherwise edit files
and verify in-editor.

When `MODULE_MONO_ENABLED`, Autowork discovers C# `AutoworkTest` subclasses
with `test_*` methods (default `.gd` suffix also matches `.cs`). Empty
`test_*` lists print a `--build-solutions` hint. Use existing ClassDB asserts
— do not invent a C# assert DSL.

**Version drift:** inspect `config_version` / `features` in `project.blazium` (or `project.godot`). Keep `blazium_4.8`-safe APIs unless the user asks to migrate.

## When to use

- Use when editing `.cs` gameplay in a Blazium/.NET project.

**When not to use:** new scripts on a GDScript project → `blazium-gdscript`.
Autowork authoring details → `blazium-autowork`.

## Workflow

1. **Inspect.** `.csproj` / Godot .NET features. Confirm bindings from the installed Blazium 0.8.x editor (`modules/mono` on `blazium_4.8`).
2. **Implement.** Partial classes, `[Export]`, `[Signal]`, `Callable` interop.
3. **Verify.** Editor build (`--build-solutions` if needed). C# `AutoworkTest`
   + `test_*` when mono is enabled.
4. **Handoff.** Note thinner JustAMCP support.

## Patterns

```csharp
using Godot;

public partial class Spinner : Node2D
{
    [Signal]
    public delegate void SpunEventHandler(float degrees);

    [Export] public float Speed { get; set; } = 90f;

    public override void _Process(double delta)
    {
        RotationDegrees += Speed * (float)delta;
        EmitSignal(SignalName.Spun, RotationDegrees);
    }
}
```

```gdscript
signal spun(degrees: float)
@export var speed: float = 90.0

func _process(delta: float) -> void:
	rotation_degrees += speed * delta
	spun.emit(rotation_degrees)
```

## Pitfalls

- **Empty C# Autowork suite** → build the C# solution; inherit AutoworkTest
  and name methods `test_*`.
- **Invented C# assert helpers** → use ClassDB asserts only.
- **Copied stock Godot C# that is not in the Blazium bindings** → `partial class`, `[Export]`, and `[Signal]` from the installed 0.8.x editor.
- **Expected full `script_tools` parity** → GDScript-first MCP.
- **`SetScript()` after you keep the wrapper** → `SetScript()` disposes the C#
  wrapper. Attach scripts last; re-fetch the node if you still need the typed
  instance. Do not invent a C# `SceneTree` scene builder as the Blazium path
  — scenes stay `.tscn` + JustAMCP / editor (`blazium-nodes-scenes`).
- **Guessed C# enum names** → training data is GDScript-biased
  (`BGMode.Sky`, not a guessed `BGModeEnum.Sky`). Verify against 4.8.x
  assemblies, not memory.

## Resources

- `blazium/modules/mono/`

## Related skills

- `blazium-gdscript` — default
- `blazium-autowork` — AutoworkTest discovery and locked asserts
