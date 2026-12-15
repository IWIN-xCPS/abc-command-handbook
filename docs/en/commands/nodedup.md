# `nodedup`

[简体中文](../../zh/commands/nodedup.md)

Duplicate high-fanout internal nodes to distribute load and inspect the tradeoff between fanout and logic count.

![High fanout node → Replicate its logic → Spread loads across copies](../figures/nodedup.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
nodedup -N 2
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    16  edge =     33  cube =    21  lev = 7
```

## How it works

Using `-N 2` raises the node count from 14 to 16 and the edge count from 29 to 33. Depth stays at seven.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
nodedup [-Nvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of fanouts to start duplication | 30 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L144) · [`Abc_CommandNodeDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2806)

Symbols in the handler · [`Abc_NtkNodeDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2808)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
