# `cover`

[简体中文](../../zh/commands/cover.md)

Decompose an AIG into local sums or exclusive sums of products to study two-level covers and sharing.

![AND-inverter graph → Find local products → SOP or XOR of products](../figures/cover.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
cover
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     3  edge =     18  cube =     9  lev = 1
```

## How it works

The example leaves three local nodes. The covers contain nine products in total, while `lev = 1` counts levels of logic nodes.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
cover [-IP num] [-sxvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | maximum number of inputs | 8 |
| `-P num` | maximum number of products | 8 |
| `-s` | toggle the use of SOPs | yes |
| `-x` | toggle the use of ESOPs | no |
| `-i` | Source · Toggle the `fUseInvs` setting | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L142) · [`Abc_CommandCover`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2869)

Symbols in the handler · [`Abc_NtkSopEsopCover`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2946)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
