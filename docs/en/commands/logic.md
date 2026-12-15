# `logic`

[简体中文](../../zh/commands/logic.md)

Convert a strashed AIG into a logic network with sum-of-products node functions for commands requiring SOP input.

![Start with the pilot AIG → Convert each binary AND → Count incoming edges · Each of 20 nodes has two incoming edges. The resulting network therefore reports 40 edges, even where several gates share a signal.](../figures/logic.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
logic
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    20  edge =     40  cube =    20  lev = 7
```

## How it works

The original graph has 20 binary ANDs. After conversion `nd = 20` and `edge = 40` show two input edges per node.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
logic [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L112) · [`Abc_CommandLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L271)

Symbols in the handler · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L303)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
