# `multi`

[简体中文](../../zh/commands/multi.md)

Group neighboring two-input ANDs into larger logic nodes. Inspect SOPs or remap the resulting logic network.

![Two AND levels → Substitute x into y → One three-input AND · The intermediate signal x can disappear if no other node uses it. The new node has a larger fanin.](../figures/multi.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
multi
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     33  bdd  =    33  lev = 4
```

## How it works

For example, `(a ∧ b) ∧ c` can become one three-input node. If another branch needs the intermediate result, `-T` limits the extra work caused by duplicating logic.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
multi [-TF <num>] [-msfch]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T <num>` | the threshold for AIG node duplication | 1 |
| `-F <num>` | the maximum fanin size after renoding | 20 |
| `-m` | creates multi-input AND graph | yes |
| `-c` | performs renoding to derive the CNF | no |
| `-s` | creates a simple AIG (no renoding) | no |
| `-f` | creates a factor-cut network | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L117) · [`Abc_CommandMulti`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L449)

Symbols in the handler · [`Abc_NtkMulti`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L457)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
