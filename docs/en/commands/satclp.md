# `satclp`

[简体中文](../../zh/commands/satclp.md)

Use SAT to collapse multilevel logic into sums of products. Bound cover size and conflicts to control expansion cost.

![Start with a multilevel AIG → Find cubes for each output → One logic level on pilot · For example, 11– covers a·b regardless of c. The separate pilot run ends with nine cubes across three output functions.](../figures/satclp.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
satclp
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     3  edge =     18  cube =     9  lev = 1
```

## How it works

One logic node drives each of the three outputs and `cube = 9` counts product terms across them. Node count alone can understate the cost of a single-level cover.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
satclp [-CLZ num] [-crsvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the limit on the SOP size of one output | 0 |
| `-L num` | the limit on the number of conflicts in one SAT call | 1000000 |
| `-Z num` | the limit on the cost of the largest output | 20000000 |
| `-c` | toggles using canonical ISOP computation | no |
| `-r` | toggles using reverse veriable ordering | no |
| `-s` | toggles shared CNF computation (non-canonical only) | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L116) · [`Abc_CommandSatClp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L324)

Symbols in the handler · [`Abc_NtkCollapseSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L408) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L411)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
