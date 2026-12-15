# `muxes`

[简体中文](../../zh/commands/muxes.md)

Implement local BDD decision branches as multiplexers to study how a decision diagram maps to hardware.

![Decision node a → Read low and high branches → Choose with a multiplexer · For a ∧ b, connect 0 to the low data input and b to the high input. Signal a becomes the selector.](../figures/muxes.svg)

## When to use

Before running the example · [`read`](read.md) → [`bdd`](bdd.md)

## Quick start

```abc
read examples/pilot.blif
bdd
muxes
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    38  edge =     55  cube =    41  lev = 8
```

## How it works

A BDD node’s low and high branches become multiplexer data inputs with variable `x` as the select. This example produces 38 nodes.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
muxes [-B num] [-gah]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-B <num>` | limit on live BDD nodes during collapsing | 1000000 |
| `-g` | toggle visualizing the global BDDs of primary outputs | no |
| `-a` | toggle using ADDs instead of BDDs | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L136) · [`Abc_CommandMuxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2358)

Symbols in the handler · [`Abc_NtkBddToMuxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2417)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`bdd`](bdd.md) · [Glossary](../glossary.md)
