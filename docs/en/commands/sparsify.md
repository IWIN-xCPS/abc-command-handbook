# `sparsify`

[简体中文](../../zh/commands/sparsify.md)

Sample on-set and off-set minterms of a combinational BDD network with up to 16 inputs. Collapse the example first because direct `bdd` conversion of the multilevel example caused this build to exit abnormally.

![Global BDD → Sample true and false rows → Partial on/off sets · The selected on-set and off-set rows constrain the new function. Rows left out of both sets remain unspecified.](../figures/sparsify.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`collapse`](collapse.md)

## Quick start

```abc
read examples/pilot.blif
strash
collapse
sparsify -N 20
print_stats
```

Example output

```text
pilot                         : i/o =   10/    6  lat =    0  nd =     6  edge =     36  bdd  =   116  lev = 1
```

## How it works

First use `collapse` to form a single-level BDD network. Each output becomes an `_on` and an `_off` output, with input combinations asserting neither left unspecified.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
sparsify [-N num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the percentage of on-set and off-set minterms (1 <= num <= 100) | 10 |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L124) · [`Abc_CommandSparsify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1426)

Symbols in the handler · [`Abc_NtkSparsify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1428)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`collapse`](collapse.md) · [Glossary](../glossary.md)
