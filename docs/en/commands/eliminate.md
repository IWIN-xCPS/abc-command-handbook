# `eliminate`

[简体中文](../../zh/commands/eliminate.md)

Substitute internal functions into fanouts to remove intermediate logic. Bound the resulting support to control local growth.

![x = a∧b, y = x∧c → Substitute x in y → y = a∧b∧c · Substituting x into y removes the intermediate signal when no other node needs it. The replacement depends on three inputs.](../figures/eliminate.svg)

## When to use

Before running the example · [`read`](read.md)

Aliases and shortcuts · `el`

## Quick start

```abc
read examples/pilot.blif
eliminate
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     9  edge =     24  aig  =    20  lev = 4
```

## How it works

Substituting `x = ab` into `y = xc` gives `y` three direct inputs. The example drops from 14 nodes and 7 levels to 9 nodes and 4 levels at the cost of wider local functions.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
eliminate [-VNI <num>] [-grsvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-V <num>` | the "value" parameter used by "eliminate" in SIS | -1 |
| `-N <num>` | the maximum node support after collapsing | 12 |
| `-I <num>` | the maximum number of iterations | 1 |
| `-g` | toggle using greedy eliminate (without "value") | no |
| `-r` | use the reverse topological order | no |
| `-s` | toggle eliminating similar nodes | no |
| `-v` | print verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L122) · [`Abc_CommandEliminate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1173)

Symbols in the handler · [`Abc_NtkEliminate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1184) · [`Abc_NtkEliminate1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1185) · [`Abc_NtkEliminateSpecial`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1186)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
