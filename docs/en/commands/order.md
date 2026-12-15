# `order`

[简体中文](../../zh/commands/order.md)

Compute a static combinational input order or read an explicit order from a file to guide later BDD construction.

![Combinational inputs → Compute or load ordering → Variable order for BDDs](../figures/order.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
order -v
```

## How it works

Without a file, `Abc_NtkFindCiOrder` searches for an order. A file requests a specific order. This run prints no permutation, so silence alone cannot establish that nothing changed.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
order [-rvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-r` | toggle reverse ordering | no |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L126) · [`Abc_CommandOrder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1378)

Symbols in the handler · [`Abc_NtkImplementCiOrder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1386) · [`Abc_NtkFindCiOrder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1387)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
