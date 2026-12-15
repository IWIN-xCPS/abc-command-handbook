# `&popart`

[简体中文](../../zh/commands/gia-popart.md)

Partition primary outputs using pivot signals and record group membership. Use `-m` to retain the largest group as the current network.

![Pivot signals → Partition primary outputs → Extract largest with -m](../figures/gia-popart.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&popart -v
```

Example output

```text
Selected 10 pivots with more than one fanout (out of 30 CIs and ANDs).
 0 : Pivot =      3  Fanout =      3
 1 : Pivot =      4  Fanout =      3
…
  2 0000000000000000000000000000000000000000000000000000000100111111  PO =      1  FF =      0
The algorithm divided 3 POs into 3 partitions.   Time =     0.00 sec
```

## How it works

This run selects ten pivots with multiple fanouts and propagates bit signatures to the outputs. Three distinct signatures give three groups of one output each.

Partitioning breaks a large problem into cones or blocks. Shared nodes and boundary signals determine how the pieces reconnect.

## Options

```text
&popart [-S num] [-imvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | random seed to select the set of pivot nodes | 0 |
| `-i` | toggle allowing only CIs to be the pivots | no |
| `-m` | toggle using the largest part as the current network | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the mapping back to the full design. Local verification results depend on boundary assumptions.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L167) · [`Abc_CommandAbc9PoPart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4753)

Symbols in the handler · [`Gia_ManFindPoPartition`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4755)

[`print_io`](print_io.md) · [`print_stats`](print_stats.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
