# `&kf`

[简体中文](../../zh/commands/gia-kf.md)

Evaluate LUTs up to sixteen inputs wide with KF. Hold the cut budget fixed when comparing cover depth across widths.

![Fixed cut budget → Vary KF width up to 16 → Compare LUT cover depth · At K = 4 the two mappings tie on size and depth but KF uses two more connections.](../figures/gia-kf.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&kf -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## How it works

On this input `&jf -K 4` and `&kf -K 4` both use seven LUTs and three levels, but KF uses two more LUT input edges. Check `edge` as a first indication of routing demand.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&kf [-KCPDW num] [-akmdcgtsvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | LUT size for the mapping (2 <= K <= 16) | 6 |
| `-C num` | the max number of priority cuts (1 <= C <= 32) | 8 |
| `-P num` | the number of cut computation processes (0 <= P <= 32) | 0 |
| `-D num` | sets the delay constraint for the mapping | best possible |
| `-W num` | min frequency when printing functions with "-w" | 5 |
| `-a` | toggles area-oriented mapping | no |
| `-e` | toggles edge vs node minimization | yes |
| `-k` | toggles coarsening the subject graph | no |
| `-m` | toggles cut minimization | no |
| `-d` | toggles using DSD to represent cut functions | no |
| `-c` | toggles mapping for CNF generation | no |
| `-g` | toggles generating AIG without mapping | no |
| `-t` | toggles cut computation using hash table | no |
| `-s` | toggles cut computation using a simple method | no |
| `-v` | toggles verbose output | no |
| `-w` | toggles very verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L122) · [`Abc_CommandAbc9Kf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4494)

Symbols in the handler · [`Kf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4496) · [`Kf_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4497)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
