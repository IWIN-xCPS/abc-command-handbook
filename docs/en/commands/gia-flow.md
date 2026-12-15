# `&flow`

[简体中文](../../zh/commands/gia-flow.md)

Interleave synthesis with LUT mapping. Optionally target average delay and include `mfs2`.

![Logic synthesis → Map into LUTs → Check both depths · The two depths on pilot count different units. Several AND levels can fit into a single LUT.](../figures/gia-flow.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&flow -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      25  lev =    5 (   4.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## How it works

Read the two `lev` values separately. The first reports an AIG depth of 5 and the `Mapping` line reports 2 LUTs on the longest mapped path.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&flow [-KC num] [-tmvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the number of LUT inputs (LUT size) | 6 |
| `-C num` | the number of cuts at a node | 8 |
| `-t` | toggle minimizing average rather than max delay | no |
| `-m` | toggle using "mfs2" in the script | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L110) · [`Abc_CommandAbc9Flow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2703)

Symbols in the handler · [`Gia_ManPerformFlow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2705) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2758) · [`Gia_ManAndNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2758) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2758)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
