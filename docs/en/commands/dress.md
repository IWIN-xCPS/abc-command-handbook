# `dress`

[简体中文](../../zh/commands/dress.md)

Transfer matching internal names from a reference file to the current logic network to trace signals across optimizations.

![Reference names → Match signals by function → Rename matched nodes](../figures/dress.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
dress examples/pilot.blif
print_stats
```

Example output

```text
Total number of equiv classes                =      15.
Participating nodes from both networks       =      28.
Participating nodes from the first network   =      14. (  93.33 % of nodes)
…
Total runtime =     0.04 sec
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  aig  =    20  lev = 7
```

## How it works

`any polarity` includes complemented matches and `same polarity` counts only direct matches. Both lines report 14, so none of these pairs requires inversion.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
dress [-C num] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the maximum number of conflicts at each node | 1000 |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L106) · [`Abc_CommandFraigDress`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L820)

Symbols in the handler · [`Abc_NtkDress`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L822) · [`Abc_NtkDress2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L823) · [`Abc_NtkSpec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L869) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L878)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
