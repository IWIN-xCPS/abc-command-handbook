# `reset_constr`

[简体中文](../../zh/commands/reset_constr.md)

Clear the active timing constraint manager before a new constraint set. No filename is needed despite the usage text.

![Active timing constraints → Clear constraint manager → Ready for new constraints](../figures/reset_constr.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`read_constr`](read_constr.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
read_constr -n ports.constr
reset_constr
```

## How it works

The command also clears the driving cell and resets maximum load to zero. Recheck both assumptions after switching constraint sets.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
reset_constr [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | prints the command summary | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L127) · [`Scl_CommandResetConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2196)

Symbols in the handler · [`Scl_ConUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2216)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`read_constr`](read_constr.md) · [Glossary](../glossary.md)
