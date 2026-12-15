# `dnsize`

[简体中文](../../zh/commands/dnsize.md)

Replace cells with smaller equivalents where timing permits. Recheck slack with `stime` after downsizing.

![Example slack on one path → Smaller cell adds 8 ps → 12 ps of local margin left · This example holds other delays fixed. A smaller input capacitance also changes the load on the previous stage. Recompute timing.](../figures/dnsize.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
dnsize
stime
```

## How it works

A branch arriving 20 ps early would retain 12 ps of local slack after an 8 ps slowdown. Resizing also changes the load seen upstream, so recheck the complete path.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
dnsize [-IJNDGTX num] [-csdvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of downsizing iterations to perform | 5 |
| `-J <num>` | the number of iterations without improvement to stop | 50 |
| `-N <num>` | limit on discrete downsizing steps at a node | 1000 |
| `-D <num>` | delay target set by the user, in picoseconds | 0 |
| `-G <num>` | delay gap during updating, in picoseconds | 1000 |
| `-T <num>` | approximate timeout in seconds | 0 |
| `-X <num>` | ratio for buffer tree estimation | 0 |
| `-c` | toggle using wire-loads if specified | no |
| `-s` | toggle using slack based on departure times | yes |
| `-d` | toggle dumping statistics into a file | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing more verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L122) · [`Scl_CommandDnsize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1775)

Symbols in the handler · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1905) · [`Abc_SclHasDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1910) · [`Abc_SclDnsizePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1916)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
