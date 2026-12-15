# `&satlut`

[简体中文](../../zh/commands/gia-satlut.md)

Search for replacement mappings in windows of an existing LUT cover using SAT. Compare LUT count and levels after remapping.

![Window of mapped LUTs → Search new cover by SAT → Compare LUT count and depth](../figures/gia-satlut.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&satlut
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## How it works

Window boundaries fix the input functions. Distinguish the underlying AIG’s `and` from the cover’s `lut` count.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&satlut [-NICDQ num] [-drwvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the limit on AIG nodes in the window (num <= 128) | 32 |
| `-I num` | the limit on the number of improved windows | 0 |
| `-C num` | the limit on the number of conflicts | 100 |
| `-D num` | the user-specified required times at the outputs | 0 |
| `-Q num` | the maximum number of edges | 0 |
| `-d` | toggles delay optimization | no |
| `-r` | toggles using reverse search | no |
| `-w` | Source · Toggle extra diagnostic output | — |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L128) · [`Abc_CommandAbc9SatLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5591)

Symbols in the handler · [`Gia_ManLutSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5593) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5674) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5679)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
