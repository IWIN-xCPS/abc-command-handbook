# `atmap`

[简体中文](../../zh/commands/atmap.md)

Specify a rectangular adder tree by rank count and bits per rank. Compress successive layers with generalized parallel counters and inspect LUT costs.

![Eight bits per rank → Compress weights 1, 2, 4, 8 → Max sum 120 needs 7 bits](../figures/atmap.svg)

## When to use

Compare counter choices for compressing several rows of partial products into fewer rows.

## Quick start

```abc
atmap -X 4 -Y 8
```

Example output

```text
GPCs are not listed on the command line. The simplest GPC (full adder) will be used.
Rectangular adder tree (X=4 Y=8 Sum=120 Out=7) mapped with GPC0=3:11:1
Ranks:    6   5   4   3   2   1   0       :    6   5   4   3   2   1   0  LUT6
…
Lev05:    1   1   1   1   1   1   1
Statistics:  GPC0 = 22.  ADD2 = 7.  Total LUT count = 29.  Total time =     0.00 sec
```

## How it works

Four ranks of weights 1, 2, 4 and 8 each hold eight bits. The largest sum is `8 × 15 = 120`, which fits the reported `Out=7` bits.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
atmap [-X num] [-Y num] [-A num] [-rvh] [GPC ...]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-X <num>` | the number of different ranks | -1 |
| `-Y <num>` | the number of bits of each rank | -1 |
| `-A <num>` | the number of arguments in the terminal adder | 2 |
| `-r` | return to the first GPC after each step | no |
| `-v` | toggle verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L74) · [`Abc_CommandATMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L108)

Symbols in the handler · [`Abc_NtkATMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L110)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
