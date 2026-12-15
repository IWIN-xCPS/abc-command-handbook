# `&flow2`

[简体中文](../../zh/commands/gia-flow2.md)

Optionally balance sums of products during synthesis and inspect mapped depth at the chosen LUT size.

![Sum of products → Optionally balance terms → Measure mapped LUT depth · Here 24 incoming edges across 7 LUTs give an average of 3.43 used pins per LUT.](../figures/gia-flow2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&flow2 -K 4 -b
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      25  lev =    5 (   4.00)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## How it works

With `-b` the example maps to 7 LUTs with 24 input edges. Dividing 24 by 7 gives about 3.43 used inputs per LUT.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&flow2 [-KC num] [-btmvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the number of LUT inputs (LUT size) | 6 |
| `-C num` | the number of cuts at a node | 8 |
| `-b` | toggle using SOP balancing during synthesis | no |
| `-t` | toggle minimizing average (not maximum) level | no |
| `-m` | toggle using "mfs2" in the script | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L111) · [`Abc_CommandAbc9Flow2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2784)

Symbols in the handler · [`Gia_ManPerformFlow2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2786) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2843) · [`Gia_ManAndNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2843) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2843)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
