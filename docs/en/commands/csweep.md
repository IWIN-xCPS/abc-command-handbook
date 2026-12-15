# `csweep`

[简体中文](../../zh/commands/csweep.md)

Sweep a structurally hashed network using local cuts. Bound cut inputs and candidate cuts per node independently.

![Hashed AIG → Enumerate K-leaf cuts → Sweep local cones](../figures/csweep.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
csweep -K 4 -C 8
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

`-K 4 -C 8` permits up to 8 cuts per node with at most 4 leaves per cut. The example stays at 20 ANDs and 7 levels, and even a wider search might find no merge.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
csweep [-C num] [-K num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | limit on the number of cuts (C >= 2) | 8 |
| `-K num` | limit on the cut size (3 <= K <= 16) | 6 |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L104) · [`Abc_CommandCSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L720)

Symbols in the handler · [`Abc_NtkCSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L725)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
