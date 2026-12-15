# `&pack`

[简体中文](../../zh/commands/gia-pack.md)

Group an existing LUT cover into capacity-limited blocks using separate direct and routed delays. LUTs must have at most six inputs.

![LUTs of up to 6 inputs → Pack into bounded blocks → Time direct and routed links](../figures/gia-pack.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&pack -N 2 -v
```

Example output

```text
Global delay = 22.
```

## How it works

The default direct and routed costs are 2 and 10. The example’s `Global delay = 22` corresponds to 10 + 2 + 10 in the units of this simplified model.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&pack [-NRD num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of LUTs in the block | 2 |
| `-R num` | the routable delay of a LUT | 10 |
| `-D num` | the direct (non-routable) delay of a LUT | 2 |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L126) · [`Abc_CommandAbc9Pack`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5341)

Symbols in the handler · [`Gia_ManLutPacking`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5343) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5406) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5411)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
