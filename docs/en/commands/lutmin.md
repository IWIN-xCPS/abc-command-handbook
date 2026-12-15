# `lutmin`

[简体中文](../../zh/commands/lutmin.md)

Start from global BDD collapse and decompose to reduce FPGA LUT count. The implementation supports four- to six-input LUTs.

![Global BDDs → Decompose for K = 4…6 → Check LUT count](../figures/lutmin.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
lutmin -K 4
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     8  edge =     29  bdd  =    31  lev = 3
```

## How it works

The example with `-K 4` produces 8 logic nodes at 3 levels. The same input through `if -K 4` uses 7 nodes at 3 levels, so a different decomposition need not reduce LUT count.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
lutmin [-K <num>] [-rvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the LUT size to use for the mapping (2 <= num) | 4 |
| `-r` | toggle using BDD variable reordering | yes |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L95) · [`Abc_CommandLutmin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L560)

Symbols in the handler · [`Abc_NtkLutmin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L562)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
