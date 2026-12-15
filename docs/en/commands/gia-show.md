# `&show`

[简体中文](../../zh/commands/gia-show.md)

Draw the current GIA in an external viewer. Use a small graph or mapped region to inspect connectivity.

![Small GIA region → Open external viewer → Inspect local connections](../figures/gia-show.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&show
```

## How it works

Separate mapped LUT boundaries from individual ANDs and compare their level counts along a path.

Graphical views project objects and dependencies onto vertices and edges. Small cones are useful for tracing an output backwards.

## Options

```text
&show [-afph]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle visualazing adders | no |
| `-f` | toggle showing only full-adders with "-a" | no |
| `-p` | toggle showing the critical path of a LUT mapping | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the renderer and graphical environment. Limit the cone before asking a layout engine to process a large design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L133) · [`Abc_CommandAbc9Show`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2953)

Symbols in the handler · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2982) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2987) · [`Gia_ManForEachLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2990) · [`Gia_ManShow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2993)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
