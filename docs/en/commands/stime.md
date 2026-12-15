# `stime`

[简体中文](../../zh/commands/stime.md)

Perform static timing analysis with Liberty models to check critical paths after mapping or resizing.

![Mapped cells → Propagate Liberty delays → Critical path timing](../figures/stime.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
stime
```

## How it works

Use `-p` for the critical path and `-a` for all nodes. If the network fails the ordering check, run `topo` so the arrival times of each gate’s inputs are available in sequence.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
stime [-X num] [-capdh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-X num` | min Cout/Cave ratio for tree estimations | 0 |
| `-c` | toggle using wire-loads if specified | no |
| `-a` | display timing information for all nodes | no |
| `-p` | display timing information for critical path | no |
| `-d` | toggle dumping statistics into a file | no |
| `-h` | print the help massage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L113) · [`Scl_CommandStime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L944)

Symbols in the handler · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L998) · [`Abc_SclTimePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1009)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
