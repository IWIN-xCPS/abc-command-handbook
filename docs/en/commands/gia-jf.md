# `&jf`

[简体中文](../../zh/commands/gia-jf.md)

Use JF cut mapping for LUTs with up to eight inputs. It favors area by default and rejects barrier buffers.

![LUT size up to 8 → Score cuts with JF → Area-oriented cover · The maximum LUT width is four here, while the realized average is 3.14 inputs per LUT.](../figures/gia-jf.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&jf -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      22  lev =    3 (2.33)  mem = 0.00 MB
```

## How it works

Here `edge = 22` and `lut = 7` give about 3.14 inputs per LUT. The `-K 4` limit applies to each LUT and permits narrower cuts in the same cover.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&jf [-KCDW num] [-akmdcgvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | LUT size for the mapping (2 <= K <= 8) | 6 |
| `-C num` | the max number of priority cuts (1 <= C <= 16) | 8 |
| `-D num` | sets the delay constraint for the mapping | best possible |
| `-W num` | min frequency when printing functions with "-w" | 5 |
| `-a` | toggles area-oriented mapping | yes |
| `-e` | toggles edge vs node minimization | yes |
| `-k` | toggles coarsening the subject graph | no |
| `-m` | toggles cut minimization | no |
| `-d` | toggles using DSD to represent cut functions | no |
| `-c` | toggles mapping for CNF generation | no |
| `-g` | toggles generating AIG without mapping | no |
| `-v` | toggles verbose output | no |
| `-w` | toggles very verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L121) · [`Abc_CommandAbc9Jf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4334)

Symbols in the handler · [`Jf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4339) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4433) · [`Sdm_ManCanRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4444) · [`Jf_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4450)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
