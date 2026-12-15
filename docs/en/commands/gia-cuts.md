# `&cuts`

[简体中文](../../zh/commands/gia-cuts.md)

Enumerate small cuts per node with separate limits on leaves and cuts retained. Local truth tables can be computed alongside them.

![Root r with children u,v → Cut with two leaves → Cut with four leaves · Each path to r crosses either cut. The green leaves are {u,v} or {a,b,c,d}. K bounds leaves and C bounds retained cuts per node.](../figures/gia-cuts.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&cuts -K 4 -C 8 -v
```

## How it works

Each cut in the example has at most 4 leaves and each node keeps at most 8 cuts. Verbose output starts on, so remove the example’s `-v` to see statistics.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&cuts [-KC num] [-tdbvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | max number of leaves (2 <= num <= 14) | 6 |
| `-C num` | max number of cuts at a node (2 <= num <= 256) | 16 |
| `-t` | toggle truth table computation and cut minimization | yes |
| `-d` | toggle dumping cuts into a text file | no |
| `-b` | Source · Toggle binary dump mode | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L174) · [`Abc_CommandAbc9Cuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5682)

Symbols in the handler · [`Gia_ManComputeCutsCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5684)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
