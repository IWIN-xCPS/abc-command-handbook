# `&if3`

[简体中文](../../zh/commands/gia-if3.md)

Recover LUT area under a delay constraint using alternatives that are equivalent by construction and resynthesis targeted at LUTs.

![Delay target → Resynthesize LUT candidates → Recover area within delay · The mapped design has two LUT levels despite five AND levels. Compare the Mapping row when targeting an FPGA.](../figures/gia-if3.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if3 -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      25  lev =    5 (   4.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## How it works

The example reports 25 ANDs in five levels and then seven LUTs in two levels. The `Mapping` line gives FPGA logic depth in `lev`.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&if3 [-KCFAR num] [-D float] [-madrspvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | Help entry · the number of LUT inputs (2 <= num <= 6) | 6 |
| `-C num` | Help entry · initial mapping cut limit (1 <= num <= 32) | 8 |
| `-F num` | Help entry · initial mapping area flow rounds | 2 |
| `-A num` | Help entry · initial mapping exact area recovery rounds | 1 |
| `-R num` | Help entry · the number of causal sharing recovery rounds | 0 |
| `-D float` | Help entry · sets the mapping delay constraint | best found |
| `-m` | Help entry · toggles truth-table cuts and support minimization | yes |
| `-a` | Help entry · toggles area-only mapping | no |
| `-d` | Help entry · toggles retaining a delay alternative | yes |
| `-r` | Help entry · toggles reverse exact-area recovery | yes |
| `-s` | Help entry · toggles construction-proved synthesis alternatives | yes |
| `-p` | Help entry · toggles LUT-network resynthesis | yes |
| `-v` | Help entry · toggles printing verbose information | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L117) · [`Abc_CommandAbc9If3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4062)

Symbols in the handler · [`Abc_CommandAbc9If3Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4064)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
