# `addbuffs`

[简体中文](../../zh/commands/addbuffs.md)

Insert buffers to balance combinational input-to-output paths in a logic network. Compare `nd` before and after for the node overhead.

![One stage versus two → Buffer the shorter branch → Two stages on both paths · The triangle passes the result of f unchanged. It adds a stage without changing y.](../figures/addbuffs.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
addbuffs
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    47  edge =     62  cube =    52  lev = 7
```

## How it works

By default the command tries buffering from either end and keeps the result with fewer nodes. The example grows from 14 to 47 nodes while the longest path stays at 7 levels.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
addbuffs [-I num] [-drvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of refinement iterations | 1000 |
| `-d` | toggle using only CI-to-CO levelized order | no |
| `-r` | toggle using only CO-to-C1 levelized order | no |
| `-v` | toggle printing optimization summary | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L78) · [`Abc_CommandAddBuffs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L647)

Symbols in the handler · [`Abc_NtkAddBuffs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L649)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
