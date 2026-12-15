# `&if4`

[简体中文](../../zh/commands/gia-if4.md)

Consider shared control functions and arithmetic covers during mapping. Compare with `&if3` to see whether mux and arithmetic logic use fewer LUTs.

![Shared control and adders → Consider specialized covers → Inspect LUT count](../figures/gia-if4.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if4 -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      25  lev =    5 (   4.00)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## How it works

Both this run and `&if3 -K 4` give seven LUTs, 24 input edges and two levels. The underlying AND graph changes in average depth without improving these three cover metrics.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&if4 [-KCFARE <num>] [-D float] [-madrsbpvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | Help entry · maximum LUT size (2 to 6) | 6 |
| `-C <num>` | Help entry · cut limit per node (1 to 32) | 8 |
| `-F <num>` | Help entry · number of area flow rounds | 2 |
| `-A <num>` | Help entry · number of exact area recovery rounds | 1 |
| `-R <num>` | Help entry · number of additional sharing recovery rounds | 0 |
| `-E <num>` | Help entry · maximum packed-cover remaps (0 disables) | auto |
| `-D float` | Help entry · mapping delay constraint | best found |
| `-m` | Help entry · toggle truth-table cuts and support minimization | yes |
| `-a` | Help entry · toggle area-only mapping | no |
| `-d` | Help entry · toggle retaining a delay alternative | yes |
| `-r` | Help entry · toggle reverse exact area recovery | yes |
| `-s` | Help entry · toggle synthesis alternatives | yes |
| `-b` | Help entry · toggle arithmetic matching with 6-LUT packing | yes |
| `-p` | Help entry · toggle LUT network resynthesis | yes |
| `-v` | Help entry · toggle verbose printout | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L118) · [`Abc_CommandAbc9If4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4072)

Symbols in the handler · [`Abc_CommandAbc9If3Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4074)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
