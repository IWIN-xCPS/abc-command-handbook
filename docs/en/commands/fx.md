# `fx`

[简体中文](../../zh/commands/fx.md)

Find recurring divisors in sums of products and extract new shared nodes to reduce literal count.

![abc, abd, abe → Extract x = ab → xc, xd, xe · The three original products use nine literals. Defining x costs two and the three shorter products cost six more, for a total of eight.](../figures/fx.svg)

## When to use

Before running the example · [`read`](read.md) → [`sop`](sop.md)

## Quick start

```abc
read examples/pilot.blif
sop
fx
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  cube =    19  lev = 7
```

## How it works

The terms `abc`, `abd` and `abe` contain 9 literals. Defining `x = ab` leaves `xc`, `xd` and `xe` for a total of 8 literals including the definition.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
fx [-SDNWMP <num>] [-sdzcnxvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S <num>` | max number of single-cube divisors to consider | 20000 |
| `-D <num>` | max number of double-cube divisors to consider | 30000 |
| `-N <num>` | max number of divisors to extract during this run | 1000000 |
| `-W <num>` | lower bound on the weight of divisors to extract | 0 |
| `-M <num>` | upper bound on literal count of divisors to extract | 4 |
| `-P <num>` | skip "fx" if cube pair count exceeds this limit | 1000000000 |
| `-s` | use only single-cube divisors | no |
| `-d` | use only double-cube divisors | no |
| `-z` | use zero-weight divisors | no |
| `-c` | use complement in the binary case | yes |
| `-n` | use new implementation of fast extract | yes |
| `-x` | use only canonical divisors (AND, XOR, MUX) | no |
| `-v` | print verbose information | no |
| `-w` | print additional information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L119) · [`Abc_CommandFastExtract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L732)

Symbols in the handler · [`Abc_NtkFxPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L734) · [`Abc_NtkSetDefaultFxParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L740) · [`Abc_NtkGetCubePairNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L863) · [`Abc_NtkFastExtract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L873) · [`Abc_NtkFxuFreeInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L874)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
