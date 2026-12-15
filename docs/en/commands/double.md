# `double`

[简体中文](../../zh/commands/double.md)

Place two parallel copies of an SOP circuit in one network for experiments requiring duplicate logic.

![One copy of pilot → Give each copy its own ports → Two parallel copies · Unlike append with shared inputs, double duplicates the ports too. Both copies have seven levels, so the depth stays seven.](../figures/double.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
double
print_stats
```

Example output

```text
pilot_2x                      : i/o =   20/    6  lat =    0  nd =    28  edge =     58  cube =    38  lev = 7
```

## How it works

Parallel copies double inputs from ten to twenty and outputs from three to six. The longest path stays at seven levels because the copies operate side by side.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
double [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L141) · [`Abc_CommandDouble`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2597)

Symbols in the handler · [`Abc_NtkDouble`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2603)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
