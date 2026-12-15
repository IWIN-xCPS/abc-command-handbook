# `extract`

[简体中文](../../zh/commands/extract.md)

Find repeated terms in multi-input XOR or AND logic so several branches can share one computation.

![Repeated AND or XOR terms → Compute once → Reuse across branches · Reusing a·b removes a duplicate computation. The adder example saves four ANDs at the same depth of 18.](../figures/extract.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
extract
print_stats
```

Example output

```text
adder8                        : i/o =   17/    9  lat =    0  and =     68  lev = 18
```

## How it works

The adder drops from 72 ANDs to 68 at the same 18 levels. Sharing previously separate computations across branches need not shorten the longest carry path.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
extract [-K <num>] [-avh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the minimum gate size to consider for extraction | 3 |
| `-a` | toggle multi-input XOR vs multi-input AND | XOR |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L132) · [`Abc_CommandExtract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2077)

Symbols in the handler · [`Abc_NtkShareXor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2079)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
