# `cubes`

[简体中文](../../zh/commands/cubes.md)

Expose products and sums in local SOPs as separate nodes to inspect the cost of individual input patterns.

![SOP ab + cd → Build ab and cd nodes → Feed one OR node](../figures/cubes.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
cubes
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    24  edge =     44  cube =    24  lev = 7
```

## How it works

For `a ∨ b` the two cubes overlap at `11`. XOR aggregation would change that point from 1 to 0, so check the cover before using `-x`.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
cubes [-xh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-x` | toggle using XOR instead of OR | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L137) · [`Abc_CommandCubes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2449)

Symbols in the handler · [`Abc_NtkSopToCubes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2451)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
