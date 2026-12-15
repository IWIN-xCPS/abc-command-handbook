# `trace`

[简体中文](../../zh/commands/trace.md)

Trace delays through a LUT network to locate critical paths. Keep the unit-delay or LUT-library model consistent across mappings.

![Two arrivals at 2 and 5 → Add one unit per pin → The later path sets 6 · At a LUT, take the maximum of input arrival plus pin delay. This local example shows why the later input controls timing.](../figures/trace.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
trace
```

Example output

```text
Max delay =   3.00. Delay trace using unit-delay model:
  1 lev :     3  ( 42.86 %)
  2 lev :     6  ( 85.71 %)
  3 lev :     7  (100.00 %)
```

## How it works

Node counts are cumulative by level. The example reports `3, 6, 7`, so level one has 3 nodes, level two adds 3 and level three adds just 1.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
trace [-lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | toggle using unit- or LUT-library-delay model | unit |
| `-v` | toggle printing optimization summary | no |
| `-h` | print the command usage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L96) · [`Abc_CommandTrace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L633)

Symbols in the handler · [`Abc_NtkDelayTracePrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L639)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`if`](if.md) · [Glossary](../glossary.md)
