# `&mulfind3`

[简体中文](../../zh/commands/gia-mulfind3.md)

A placeholder for multiplier detection. It currently performs no search.

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

Use this example to see what the command returns.

```abc
read examples/lab/adder8.blif
strash
&get
&mulfind3 -v
```

## How it works

The example stays silent even with `-v`. To distinguish an empty report from a search that found zero multipliers, use `&mulfind -v` for cut matches and candidate counts.

## Options

```text
&mulfind3 [-IF num] [-lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the bit-width of the first input if known | 0 |
| `-F num` | the fanout limit | 4 |
| `-l` | toggles using literals instead of nodes | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L89) · [`Abc_CommandAbc9MulFind3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1174)

Symbols in the handler · [`Gia_ManMulFindNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1176) · [`Abc_CommandAbc9MulFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1219)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
