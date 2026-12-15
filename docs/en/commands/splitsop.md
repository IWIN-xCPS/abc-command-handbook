# `splitsop`

[简体中文](../../zh/commands/splitsop.md)

Split SOP nodes exceeding a product-term limit into smaller nodes and inspect changes in local size and depth.

![Large SOP node → Limit products per node → Several smaller nodes](../figures/splitsop.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`collapse`](collapse.md) → [`sop`](sop.md)

## Quick start

```abc
read examples/pilot.blif
strash
collapse
sop
splitsop -N 3
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     32  cube =    11  lev = 2
```

## How it works

The threshold `-N 3` applies to individual nodes. The example ends with 11 cubes across seven nodes and two logic levels on the longest path.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
splitsop [-N num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the maximum number of cubes after splitting | 100 |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L139) · [`Abc_CommandSplitSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2598)

Symbols in the handler · [`Abc_NtkSplitSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2600)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`collapse`](collapse.md) · [Glossary](../glossary.md)
