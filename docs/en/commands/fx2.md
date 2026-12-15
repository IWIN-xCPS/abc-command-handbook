# `fx2`

[简体中文](../../zh/commands/fx2.md)

Use accelerated unate divisor extraction on an SOP network. Keep the cube-pair budget fixed when comparing with `fx`.

![SOP cube pairs → Limit pairs with -P → Extract unate divisors](../figures/fx2.svg)

## When to use

Before running the example · [`read`](read.md) → [`sop`](sop.md)

## Quick start

```abc
read examples/pilot.blif
sop
fx2
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  cube =    19  lev = 7
```

## How it works

`-P` skips extraction when the cube-pair count is too high. To limit single- and double-cube candidates separately with `-S` and `-D`, switch to the legacy algorithm with `-n`.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
fx2 [-SDNWMP <num>] [-sdzcnxvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S <num>` | max number of single-cube divisors to consider | 20000 |
| `-D <num>` | max number of double-cube divisors to consider | 30000 |
| `-N <num>` | max number of divisors to extract during this run | 1000000 |
| `-W <num>` | lower bound on the weight of divisors to extract | 0 |
| `-M <num>` | upper bound on literal count of divisors to extract | 4 |
| `-P <num>` | skip "fx2" if cube pair count exceeds this limit | 1000000000 |
| `-s` | toggle using only single-cube divisors | no |
| `-d` | toggle using only double-cube divisors | no |
| `-z` | toggle using zero-weight divisors | no |
| `-c` | toggle using complement in the binary case | yes |
| `-n` | toggle using accelerated implementation of fast extract | yes |
| `-x` | toggle using only canonical divisors (AND, XOR, MUX) | no |
| `-v` | toggle verbose printout | no |
| `-w` | toggle additional printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L120) · [`Abc_CommandFastExtract2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L941)

Symbols in the handler · [`Abc_NtkFx2Perform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L943) · [`Abc_NtkSetDefaultFxParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L949) · [`Abc_Fx2ReadNumber`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L956) · [`Abc_NtkGetCubePairNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1032) · [`Abc_NtkFastExtract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1042)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
