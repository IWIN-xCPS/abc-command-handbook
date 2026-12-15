# `&wlut`

[简体中文](../../zh/commands/gia-wlut.md)

Export the current LUT cover as binary data. Keep its matching graph to interpret the node IDs.

![LUT cover on current GIA → Encode node references → Binary mapping file](../figures/gia-wlut.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&wlut cover.bin
```

Output files · `cover.bin`

Example output

```text
Successfully dumped 1764 bytes of binary data.
```

## How it works

The recorded binary cover occupies 1764 bytes. Keep it together with the graph used to produce it.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&wlut [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L100) · [`Abc_CommandAbc9WriteLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1897)

Symbols in the handler · [`Gia_AigerWriteLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1899) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1931)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
