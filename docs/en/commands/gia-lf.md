# `&lf`

[简体中文](../../zh/commands/gia-lf.md)

Map with LF using estimated shared area and actual reference costs. Try cut splitting or additional mux candidates to assess the change.

![Candidate LUT cuts → Estimate shared area → Reprice by reference count](../figures/gia-lf.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&lf -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      22  lev =    3 (2.33)  mem = 0.00 MB
```

## How it works

Each comparison needs an unmapped graph. If you see `Current AIG has mapping`, use `&st` to clear the cover or reload the original graph for an identical starting point.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&lf [-KCFARLEDM num] [-kmupstgvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | LUT size for the mapping (2 <= K <= 13) | 6 |
| `-C num` | the max number of priority cuts (1 <= C <= 32) | 8 |
| `-F num` | the number of area flow rounds | 4 |
| `-A num` | the number of exact area rounds | 1 |
| `-R num` | the delay relaxation ratio (num >= 0) | 0 |
| `-L num` | the fanout limit for coarsening XOR/MUX (num >= 2) | 3 |
| `-E num` | the area/edge tradeoff parameter (0 <= num <= 100) | 1 |
| `-D num` | sets the delay constraint for the mapping | best possible |
| `-W num` | Source · Set the diagnostic limit `nVerbLimit` | — |
| `-M num` | LUT size when cofactoring is performed (0 <= num <= 100) | 0 |
| `-e` | toggles edge vs node minimization | yes |
| `-k` | toggles coarsening the subject graph | yes |
| `-m` | toggles cut minimization | no |
| `-u` | toggles using additional MUXes | no |
| `-p` | toggles power-aware cut selection heuristics | no |
| `-s` | toggles generating AIG without mapping | no |
| `-t` | toggles optimizing average rather than maximum level | no |
| `-g` | toggles using cut splitting | no |
| `-v` | toggles verbose output | no |
| `-w` | toggles very verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L123) · [`Abc_CommandAbc9Lf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4660)

Symbols in the handler · [`Lf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4665) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4834) · [`Lf_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4854)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
