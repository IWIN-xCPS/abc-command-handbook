# `expand`

[简体中文](../../zh/commands/expand.md)

Expand cubes in a single-level SOP without entering the off-set. Omitting the file uses the current function’s complement as the off-set.

![AND is true only at 11 → Try dropping b → Reject the added point 10 · The larger cube 1– includes 10, where AND must be 0. Dropping a fails at 01, so both literals must stay.](../figures/expand.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/flows/and.blif
expand
print_stats
```

Example output

```text
Warning: Using the complement of the current network as its offset.
gate                          : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     1  lev = 1
```

## How it works

Expanding AND’s `11` to `1-` would include the off-set point `10`. Neither literal can be dropped, so one two-literal product remains.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
expand [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L138) · [`Abc_CommandExpand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2515)

Symbols in the handler · [`Abc_NtkExpandCubes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2517) · [`Abc_NtkLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2544) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2553) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2558) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2566)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
