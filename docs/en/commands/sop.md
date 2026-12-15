# `sop`

[简体中文](../../zh/commands/sop.md)

Convert local node functions to sums of products for cube inspection or further splitting of large nodes.

![Local function → Express as product terms → OR of the products](../figures/sop.svg)

## When to use

Before running the example · [`read`](read.md) → [`bdd`](bdd.md)

## Quick start

```abc
read examples/pilot.blif
bdd
sop
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  cube =    17  lev = 7
```

## How it works

A cube such as `1-` covers both `10` and `11`. The reported `cube = 17` totals the local cubes across 14 nodes.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
sop [-C num] [-sdnh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the limit on the number of cubes at a node | 1000000 |
| `-s` | toggles cube sort when converting from BDDs | yes |
| `-d` | Select positive polarity. The last of `-d` and `-n` wins. | no |
| `-n` | Select negative polarity. Repeating the flag keeps this mode. | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L123) · [`Abc_CommandSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1164)

Symbols in the handler · [`Abc_NtkFaninSort`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1166) · [`Abc_NtkSortSops`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1214) · [`Abc_NtkBddToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1217) · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1222)

[`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`bdd`](bdd.md) · [Glossary](../glossary.md)
