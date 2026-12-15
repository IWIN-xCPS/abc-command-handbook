# `read_constr`

[简体中文](../../zh/commands/read_constr.md)

Load timing constraints for a standard-cell design. The new format binds constraints by port names, so load the design first.

![Timing constraint file → Bind by port name → Constraints on the design](../figures/read_constr.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
read_constr -n ports.constr
print_constr
```

## How it works

In the new format, `.input_arrival a 1.5` assigns an arrival time to input a. If `Cannot find input` appears after renaming, use `print_io` to check the current port names.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
read_constr [-nvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-n` | toggle using new constraint file format | no |
| `-v` | toggle printing verbose information | no |
| `-h` | prints the command summary | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L124) · [`Scl_CommandReadConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2011)

Symbols in the handler · [`Abc_SclReadTimingConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2014) · [`Scl_ConRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2062) · [`Scl_ConUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2063)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
