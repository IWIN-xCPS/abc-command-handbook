# `bidec`

[简体中文](../../zh/commands/bidec.md)

Try bi-decomposition on nodes with local AIG functions, expressing a complex function as a combination of two subfunctions.

![Local AIG function → Seek subfunctions g and h → Combine g and h](../figures/bidec.svg)

## When to use

Before running the example · [`read`](read.md) → [`aig`](aig.md)

## Quick start

```abc
read examples/pilot.blif
aig
bidec
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  aig  =    20  lev = 7
```

## How it works

One bi-decomposition of `a ∧ b ∧ c ∧ d` ANDs the partial functions `a ∧ b` and `c ∧ d`. Their input sets affect the cost.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
bidec [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L135) · [`Abc_CommandBidec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2300)

Symbols in the handler · [`Abc_NtkBidecResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2305)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`aig`](aig.md) · [Glossary](../glossary.md)
