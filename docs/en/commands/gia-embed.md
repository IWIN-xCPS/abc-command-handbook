# `&embed`

[简体中文](../../zh/commands/gia-embed.md)

Estimate placement by high-dimensional graph embedding and inspect which connected logic should be nearby.

![Node connectivity → Embed graph in space → Estimate nearby locations](../figures/gia-embed.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&embed -I 2 -r -v
```

Example output

```text
Setup      =     0.00 sec
Dimensions =     0.00 sec
Matrix     =     0.00 sec
…
 2 : HPWL = 4.997870e+05  Time =     0.00 sec
Refinement =     0.00 sec
```

## How it works

With `-r` enabling placement refinement, `-I 2` requests two iterations. Lower `HPWL` means a smaller estimated total wire length using bounding-box half-perimeters.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
&embed [-DI <num>] [-rdlscvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D num` | the number of dimensions for embedding | 30 |
| `-I num` | the number of refinement iterations | 10 |
| `-r` | toggle the use of refinement | no |
| `-c` | toggle clustered representation | no |
| `-d` | toggle dumping placement into a Gnuplot file | no |
| `-l` | toggle dumping Gnuplot for large placement | no |
| `-s` | toggle showing image if Gnuplot is installed | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L89) · [`Abc_CommandAbc9Embed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1791)

Symbols in the handler · [`Gia_ManSolveProblem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1860)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
