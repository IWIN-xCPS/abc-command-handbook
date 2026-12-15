# `power`

[简体中文](../../zh/commands/power.md)

Estimate power using Liberty data and switching across simulation frames. Prefix frames provide a warm-up period.

![Warm-up frames → Measure switching → Liberty power estimate](../figures/power.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
power
```

## How it works

The `Static` value sums cell leakage. The `Dynamic` value combines `Internal` switching inside cells with `External` charging and discharging of output loads.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
power [-X num] [-F num] [-P num] [-ch]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-X num` | min Cout/Cave ratio for tree estimations | 0 |
| `-F num` | number of frames to simulate for switching | 48 |
| `-P num` | number of prefix frames for switching | 16 |
| `-c` | toggle using wire-loads if specified | no |
| `-h` | print the help massage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L114) · [`Scl_CommandPower`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L842)

Symbols in the handler · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L908) · [`Abc_SclPowerPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L919)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
