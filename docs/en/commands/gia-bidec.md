# `&bidec`

[简体中文](../../zh/commands/gia-bidec.md)

Rewrite a LUT-mapped GIA using bi-decomposition. Run `&if` first if mapping data is absent.

![Mapped LUT function → Split into two functions → Recombine local logic · For f = ab ∨ cd, two independent products feed an OR. Remap the result before counting LUTs.](../figures/gia-bidec.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&bidec
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      24  lev =    5 (   4.67)  mem = 0.00 MB
```

## How it works

Bi-decomposition combines two simpler functions to realize a local function. The example returns 24 ANDs at 5 levels, so remap to count the resulting LUTs.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&bidec [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | **No effect.** Does not control level updates. | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L158) · [`Abc_CommandAbc9Bidec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4139)

Symbols in the handler · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4166) · [`Gia_ManPerformBidec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4171)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
