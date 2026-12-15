# `&force`

[简体中文](../../zh/commands/gia-force.md)

Iteratively refine a one-dimensional order with FORCE to study how ordering affects connection span.

![Initial linear order → Reorder with FORCE → Compare connection spans](../figures/gia-force.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&force -I 2
```

Example output

```text
i/o =     10/      3  node =       5  obj =      18  mem = 0.00 MB
 1 : Span = 7.300000e+01  Cut =      8  ( 0.00 %)  CutR =      9  Total =     0.00 sec  Sort =     0.00 sec
 2 : Span = 7.300000e+01  Cut =      8  ( 0.00 %)  CutR =      9  Total =     0.00 sec  Sort =     0.00 sec
```

## How it works

`Span` measures connection span in the ordering. Both iterations report `7.300000e+01`, or 73, so the second iteration brings no reduction in that measure.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
&force [-I <num>] [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the number of refinement iterations | 20 |
| `-c` | toggle clustered representation | yes |
| `-v` | toggle verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L88) · [`Abc_CommandAbc9Force`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1727)

Symbols in the handler · [`For_ManExperiment`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1766)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
