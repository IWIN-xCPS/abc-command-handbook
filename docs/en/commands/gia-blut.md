# `&blut`

[简体中文](../../zh/commands/gia-blut.md)

Rebalance logic for a target LUT input capacity. Remap before comparing LUT counts and depth.

![Target LUT capacity → Reshape logic levels → Remap to measure depth](../figures/gia-blut.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&blut -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
```

## How it works

The four-input target gives 20 ANDs at 5 levels. Packing two subfunctions together depends on how many distinct inputs they need in total.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&blut [-KC num] [-mravh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | LUT size for the mapping (2 <= K <= 6) | 6 |
| `-C num` | the max number of priority cuts (1 <= C <= 8) | 8 |
| `-n` | Source · Toggle the previous implementation | — |
| `-m` | toggle performing MUX restructuring | yes |
| `-r` | toggle performing recursive restructuring | yes |
| `-a` | toggle performing area-oriented restructuring | yes |
| `-v` | toggle printing verbose information | no |
| `-w` | **No effect.** Does not add diagnostic output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L131) · [`Abc_CommandAbc9BalanceLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2606)

Symbols in the handler · [`Gia_ManBalanceLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2608) · [`Gia_ManLutBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2609)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
