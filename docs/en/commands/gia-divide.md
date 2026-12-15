# `&divide`

[简体中文](../../zh/commands/gia-divide.md)

Split at a logic level and write two AIG files. The backend asserts exactly two parts. A zero level selects the midpoint automatically.

![Layered GIA → Cut at one logic level → Two AIG files · The ten signals crossing level 3 become the interface between files. Preserve their order when reconnecting them.](../figures/gia-divide.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&divide -P 2
```

Output files · `examples/pilot_part0.aig` · `examples/pilot_part1.aig`

Example output

```text
Dividing at level 3 (total levels = 7).  Found 10 nodes at the cut
Part 0: PI = 10, PO = 10, AND = 12, written to examples/pilot_part0.aig
Part 1: PI = 10, PO = 3, AND = 8, written to examples/pilot_part1.aig
```

## How it works

The cut at level 3 has 10 signals. Connect the first part’s 10 outputs to the second part’s 10 inputs in order to recover the original three outputs.

Partitioning breaks a large problem into cones or blocks. Shared nodes and boundary signals determine how the pieces reconnect.

## Options

```text
&divide [-P num] [-L num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | number of parts to divide into | 2 |
| `-L num` | cut level (0 = automatic middle level) | 0 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

The two partitions are written beside the input. Save any previous partitions before running the example again.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L172) · [`Abc_CommandAbc9Divide`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L5111)

Symbols in the handler · [`Gia_ManDupSplit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L5113)

[`print_io`](print_io.md) · [`print_stats`](print_stats.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
