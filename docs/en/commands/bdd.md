# `bdd`

[简体中文](../../zh/commands/bdd.md)

Convert local node functions to binary decision diagrams for subsequent variable-based analysis.

![Example local AND → Fix a to 0 or 1 → Only test b when a = 1 · Follow the edge labeled by the variable value. At a = 0 the function is already zero. At a = 1 it equals b.](../figures/bdd.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
bdd
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  bdd  =    29  lev = 7
```

## How it works

The example retains 14 network nodes. The `bdd = 29` statistic measures decision-diagram size and is useful when reordering variables.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
bdd [-rsh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-r` | **No effect.** Does not control BDD variable reordering. | — |
| `-s` | toggles constructing BDDs directly from SOPs | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L124) · [`Abc_CommandBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1253)

Symbols in the handler · [`Abc_NtkSopToBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1288) · [`Abc_NtkToBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1294)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
