# `print_constr`

[简体中文](../../zh/commands/print_constr.md)

Print timing constraints from the active constraint manager. Despite the usage text, printing needs no filename.

![Constraint manager → Read active settings → Timing constraints](../figures/print_constr.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`read_constr`](read_constr.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
read_constr -n ports.constr
print_constr
```

## How it works

Read defaults such as `.default_input_arrival` before the per-port exceptions. An input can be missing from the individual lines because its arrival matches the default.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
print_constr [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | prints the command summary | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L126) · [`Scl_CommandPrintConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2152)

Symbols in the handler · [`Scl_ConGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2154) · [`Scl_ConWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2173)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`read_constr`](read_constr.md) · [Glossary](../glossary.md)
