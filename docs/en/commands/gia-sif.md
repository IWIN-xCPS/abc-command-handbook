# `&sif`

[简体中文](../../zh/commands/gia-sif.md)

Run the SIF mapping path on a GIA. Compare it with &if under matching device constraints.

![GIA and device limits → Map using SIF → Compare against &if](../figures/gia-sif.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&sif
&ps
```

Example output

```text
Combinational delay (2) cannot be improved.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

The example reports no improvement over combinational delay two. Check whether the next `&ps` actually shows a mapping row.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&sif [-K num] [-evh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | sets the LUT size for the mapping | 6 |
| `-e` | toggles the evaluation mode | no |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L120) · [`Abc_CommandAbc9Sif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4268)

Symbols in the handler · [`Gia_ManSifPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4270)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
