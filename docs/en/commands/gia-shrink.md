# `&shrink`

[简体中文](../../zh/commands/gia-shrink.md)

Shrink logic using boundaries of the current mapping. Compare results at the same LUT width.

![Current mapping boundaries → Shrink enclosed logic → Compare at fixed LUT width](../figures/gia-shrink.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&shrink
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      21  lev =    5 (   4.33)  mem = 0.00 MB
```

## How it works

The result has 21 ANDs and five levels. Remap at the same K to assess LUT area.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&shrink [-N num] [-lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the max fanout count to skip a divisor | 50 |
| `-l` | toggle level update during shrinking | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L129) · [`Abc_CommandAbc9Shrink`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2443)

Symbols in the handler · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2483) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2488) · [`Gia_ManMapShrink4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2490) · [`Gia_ManMapShrink6`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2492)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
