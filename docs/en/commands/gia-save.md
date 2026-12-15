# `&save`

[简体中文](../../zh/commands/gia-save.md)

Compare the current LUT mapping with the session's best result and update the first slot if selected. Retrieve it with &load.

![Current LUT mapping → Compare against the best → Update if preferred](../figures/gia-save.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&save
&load
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## How it works

Use `-a` to prioritize area. The retrieved four-input cover uses seven LUTs in three levels.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&save [-ah]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle using area as the primary metric | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L85) · [`Abc_CommandAbc9Save`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1339)

Symbols in the handler · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1361) · [`Gia_ManCompareWithBest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1366) · [`Gia_ManStopP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1369) · [`Gia_ManDupWithAttributes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1370)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
