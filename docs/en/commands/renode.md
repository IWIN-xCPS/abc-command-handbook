# `renode`

[简体中文](../../zh/commands/renode.md)

Group an AIG into larger logic nodes by selecting cuts. Optimize for either SOP cube count or BDD size.

![AIG cuts → Score alternative cuts → Larger logic nodes](../figures/renode.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `ren`

## Quick start

```abc
read examples/pilot.blif
strash
renode -K 4
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    12  edge =     28  aig  =    20  lev = 5
```

## How it works

`-K 4` limits each cut to four leaves, yielding `nd = 12` and `lev = 5` here. The default cost counts factored-form literals and can favor a different result from minimum LUT count.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
renode [-KCFA <num>] [-sbciav]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the max cut size for renoding (2 < num < 16) | 8 |
| `-C <num>` | the max number of cuts used at a node (0 < num < 2^12) | 4 |
| `-F <num>` | the number of area flow recovery iterations (num >= 0) | 1 |
| `-A <num>` | the number of exact area recovery iterations (num >= 0) | 1 |
| `-a` | toggles area-oriented mapping | no |
| `-b` | toggles minimizing BDD nodes instead of FF lits | no |
| `-s` | toggles minimizing SOP cubes instead of FF lits | no |
| `-c` | toggles minimizing CNF clauses instead of FF lits | no |
| `-i` | toggles minimizing MV-SOP instead of FF lits | no |
| `-v` | print verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L118) · [`Abc_CommandRenode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L563)

Symbols in the handler · [`Abc_NtkRenode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L574)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
