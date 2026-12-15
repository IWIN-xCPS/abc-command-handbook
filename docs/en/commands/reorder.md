# `reorder`

[简体中文](../../zh/commands/reorder.md)

Reorder local BDD variables by sifting to try to reduce decision-diagram size.

![Start from local BDDs → Try another variable order → Check the size on pilot · Changing the decision order can change BDD size without changing a function. On this design the total stays at 29.](../figures/reorder.svg)

## When to use

Before running the example · [`read`](read.md) → [`bdd`](bdd.md)

## Quick start

```abc
read examples/pilot.blif
bdd
reorder
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  bdd  =    29  lev = 7
```

## How it works

The `bdd` count is 29 before and after this example. Small functions may offer little scope for improvement, so record both counts.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
reorder [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L134) · [`Abc_CommandReorder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2242)

Symbols in the handler · [`Abc_NtkBddReorder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2247)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`bdd`](bdd.md) · [Glossary](../glossary.md)
