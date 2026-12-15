# `&flow3`

[简体中文](../../zh/commands/gia-flow3.md)

Run integrated synthesis and mapping with `mfs2` enabled by default. Load a LUT library with `read_lut` before selecting library mode.

![Synthesis and mapping → Optimize with mfs2 → Reassess LUT cover · Compared with &flow, the internal AND count drops from 25 to 22. The LUT count and LUT depth remain unchanged.](../figures/gia-flow3.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&flow3 -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      22  lev =    5 (   4.00)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## How it works

Compared with `&flow -K 4`, the example uses 22 ANDs instead of 25. Both map to 7 LUTs at depth 2, so compare the mapping rows for the target fabric.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&flow3 [-KC num] [-btmlvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the number of LUT inputs (LUT size) | 6 |
| `-C num` | the number of cuts at a node | 8 |
| `-b` | toggle using SOP balancing during synthesis | no |
| `-t` | toggle minimizing average (not maximum) level | no |
| `-m` | toggle using "mfs2" in the script | yes |
| `-l` | toggle using previously entered LUT library | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L112) · [`Abc_CommandAbc9Flow3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2870)

Symbols in the handler · [`Gia_ManPerformFlow3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2872)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
