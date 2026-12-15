# `&mf`

[简体中文](../../zh/commands/gia-mf.md)

Find a LUT cover with MF priority cuts. Vary area-flow and local exact-area rounds independently to study the cost of shared logic.

![MF priority cuts → Estimate area flow → Refine local exact area · Area flow assigns half the cost to each of two consumers. Exact recovery checks which references actually disappear.](../figures/gia-mf.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&mf -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      22  lev =    3 (2.33)  mem = 0.00 MB
```

## How it works

Area flow distributes the cost of an upstream LUT among its consumers. Exact area recovery checks actual references, so the whole LUT is saved only when the last consumer switches away.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&mf [-KCFARLED num] [-akmcgvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | LUT size for the mapping (2 <= K <= 10) | 6 |
| `-C num` | the max number of priority cuts (1 <= C <= 16) | 8 |
| `-F num` | the number of area flow rounds | 2 |
| `-A num` | the number of exact area rounds | 1 |
| `-R num` | the delay relaxation ratio (num >= 0) | 0 |
| `-L num` | the fanout limit for coarsening XOR/MUX (num >= 2) | 3 |
| `-E num` | the area/edge tradeoff parameter (0 <= num <= 100) | 1 |
| `-D num` | sets the delay constraint for the mapping | best possible |
| `-W num` | Source · Set the diagnostic limit `nVerbLimit` | — |
| `-a` | toggles area-oriented mapping | no |
| `-e` | toggles edge vs node minimization | yes |
| `-k` | toggles coarsening the subject graph | yes |
| `-m` | toggles cut minimization | no |
| `-c` | toggles mapping for CNF generation | no |
| `-l` | toggles mapping for literals | no |
| `-g` | toggles generating AIG without mapping | no |
| `-v` | toggles verbose output | no |
| `-w` | toggles very verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L124) · [`Abc_CommandAbc9Mf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4905)

Symbols in the handler · [`Mf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4910) · [`Mf_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5060) · [`Abc_CommandAbc9Lf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5063) · [`Cnf_DataFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5067)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
