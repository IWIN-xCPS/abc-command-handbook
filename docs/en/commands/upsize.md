# `upsize`

[简体中文](../../zh/commands/upsize.md)

Increase drive strength selectively on critical paths and compare delay gains against area cost.

![Critical path → Increase selected drives → Compare delay and area](../figures/upsize.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
upsize
stime
```

## How it works

The `-W` window admits near-critical outputs, and `-R` controls the share of critical nodes updated. If another path becomes limiting after the slowest improves, a wider window can consider both.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
upsize [-IJWRNDGTXB num] [-csdvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of upsizing iterations to perform | 1000 |
| `-J <num>` | the number of iterations without improvement to stop | 50 |
| `-W <num>` | delay window (in percent) of near-critical COs | 1 |
| `-R <num>` | ratio of critical nodes (in percent) to update | 10 |
| `-N <num>` | limit on discrete upsizing steps at a node | 1000 |
| `-D <num>` | delay target set by the user, in picoseconds | 0 |
| `-G <num>` | delay gap during updating, in picoseconds | 0 |
| `-T <num>` | approximate timeout in seconds | 0 |
| `-X <num>` | ratio for buffer tree estimation | 0 |
| `-B <num>` | frequency of bypass transforms | 0 |
| `-c` | toggle using wire-loads if specified | no |
| `-s` | toggle using slack based on departure times | yes |
| `-d` | toggle dumping statistics into a file | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing more verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L121) · [`Scl_CommandUpsize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1562)

Symbols in the handler · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1728) · [`Abc_SclHasDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1733) · [`Abc_SclUpsizePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1739)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
