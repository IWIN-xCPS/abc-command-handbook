# `&iff`

[简体中文](../../zh/commands/gia-iff.md)

Explore structured LUT implementations starting from a mapped GIA. The experiment requires a current LUT library. Packing four-input LUTs needs a library with a maximum size of seven or ten.

![Mapped GIA and LUT library → Try structured LUTs → Evaluate packing choices · One pin of the second LUT receives the first LUT’s output. At most seven distinct external inputs fit in this pair.](../figures/gia-iff.svg)

## When to use

Before running the example · [`read_lut`](read_lut.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lut packing7.lut
read examples/pilot.blif
strash
&get
&if -K 4
&iff -v
```

## How it works

Cascading two four-input LUTs uses one pin on the second LUT for the first LUT’s result, leaving at most 4 + 3 = 7 external inputs. A third stage raises that limit to ten.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&iff [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing optimization summary | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L114) · [`Abc_CommandAbc9Iff`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3690)

Symbols in the handler · [`Gia_ManIffTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3692) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3713)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read_lut`](read_lut.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
