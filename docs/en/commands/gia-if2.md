# `&if2`

[简体中文](../../zh/commands/gia-if2.md)

Map priority cuts directly on the GIA and recover LUT area. With structural choices, the defaults retain four nontrivial cuts and remove irrelevant variables.

![GIA nodes → Rank priority cuts → Recover LUT area · Multiply each LUT count by its used pins. The example has 2 + 6 + 16 = 24 edges.](../figures/gia-if2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if2 -K 4
&ps -l
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
LUT = 7 : 2=1 14.3 %  3=2 28.6 %  4=4 57.1 %  Ave = 3.43
```

## How it works

Use the `&ps -l` histogram to check the edge count. One 2-input, two 3-input and four 4-input LUTs use 2 + 6 + 16 = 24 input pins.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&if2 [-KCFA num] [-D float] [-madvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the number of LUT inputs (2 <= num <= 6) | 6 |
| `-C num` | the maximum number of nontrivial cuts (1 <= num <= 32) | 3 |
| `-F num` | the number of area flow rounds after initialization | 1 |
| `-A num` | the number of exact area recovery iterations | 1 |
| `-D float` | sets the mapping delay constraint | best found |
| `-m` | toggles truth-table cuts and support minimization | no |
| `-a` | toggles area-only mapping | no |
| `-d` | toggles retaining a delay alternative | yes |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L116) · [`Abc_CommandAbc9If2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3838)

Symbols in the handler · [`If2_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3846) · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3849) · [`If2_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3900)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
