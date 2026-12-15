# `&of`

[简体中文](../../zh/commands/gia-of.md)

Search for a LUT cover on an unmapped GIA. The objective can switch from maximum to average depth.

![Unmapped GIA → Select max or mean depth → Optimize LUT cover](../figures/gia-of.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&of -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      23  lev =    3 (2.33)  mem = 0.00 MB
```

## How it works

On the `Mapping` line, `lev = 3 (2.33)` means a maximum of three LUT levels and an average of about 2.33 across three outputs. Shortening a shallower path can change the number in parentheses.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&of [-KCFARLEDNMQ num] [-kmpgtvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | LUT size for the mapping (2 <= K <= 6) | 4 |
| `-C num` | the max number of priority cuts (1 <= C <= 32) | 16 |
| `-F num` | the number of area flow rounds | 3 |
| `-A num` | the number of exact area rounds | 4 |
| `-R num` | the delay relaxation ratio (num >= 0) | 0 |
| `-L num` | the fanout limit for coarsening XOR/MUX (num >= 2) | 3 |
| `-E num` | the area/edge tradeoff parameter (0 <= num <= 100) | 10 |
| `-D num` | sets the delay constraint for the mapping | best possible |
| `-N num` | delay of the first LUT | 10 |
| `-M num` | delay of the second LUT | 2 |
| `-Q num` | the number of fast non-routable edges | 0 |
| `-e` | toggles edge vs node minimization | yes |
| `-k` | toggles coarsening the subject graph | no |
| `-m` | toggles cut minimization | no |
| `-p` | toggles power-aware cut selection heuristics | no |
| `-g` | toggles generating AIG without mapping | no |
| `-t` | toggles optimizing average rather than maximum level | no |
| `-v` | toggles verbose output | no |
| `-w` | toggles very verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L125) · [`Abc_CommandAbc9Of`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5110)

Symbols in the handler · [`Of_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5112) · [`Of_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5113) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5285)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
