# `&lnetmap`

[简体中文](../../zh/commands/gia-lnetmap.md)

Try LNet’s grouped-output LUT mapping. The resulting logic network goes to the ordinary workspace for inspection with `print_stats`.

![Grouped GIA outputs → Map with LNet LUTs → Regular ABC network](../figures/gia-lnetmap.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&lnetmap -O 1
```

## How it works

The group width `-O` must divide the combinational output count and cannot exceed 64. For three outputs choose 1 or 3, since 2 trips an assertion before grouping.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&lnetmap [-IO num] [-fxvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the input support size | 6 |
| `-O num` | the output group size | 2 |
| `-f` | toggles using fixed primitives | no |
| `-x` | toggles using another computation | yes |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L130) · [`Abc_CommandAbc9LNetMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5830)

Symbols in the handler · [`Gia_ManPerformLNetMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5832) · [`Abc_CommandAbc9BCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5882)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
