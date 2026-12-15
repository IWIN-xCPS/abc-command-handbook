# `&lutabsorb`

[简体中文](../../zh/commands/gia-lutabsorb.md)

Try folding a shared LUT into every consuming LUT. The shared node can disappear only if every merged function fits the target width.

![Shared LUT → Check each merged fanout → Absorb if all fit · Count b once. This consumer fits a four-input LUT after expansion. The other consumers must fit too.](../figures/gia-lutabsorb.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&lutabsorb -K 4
&ps
```

Example output

```text
lutabsorb: K=4 M=8 R=1  LUTs 7 -> 7 (-0)
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## How it works

Suppose a shared node t uses a and b, and its consumer uses t, b, c and d. Expanding t and counting b only once leaves four distinct inputs, so this branch fits a four-input LUT.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&lutabsorb [-KMR <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the max LUT size after absorption (2 <= num <= 32) | 4 |
| `-M <num>` | the max fanout count of a candidate LUT | 8 |
| `-R <num>` | the number of passes | 1 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L129) · [`Abc_CommandAbc9LutAbsorb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5712)

Symbols in the handler · [`Gia_ManLutAbsorb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5714) · [`Abc_MinInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5718) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5782) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5792) · [`Gia_ManLutNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5796)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
