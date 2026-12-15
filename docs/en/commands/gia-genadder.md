# `&genadder`

[简体中文](../../zh/commands/gia-genadder.md)

Generate an adder at a chosen operand width.

![Operand width n → Add two n-bit operands → Adder circuit · Two 8-bit operands supply 16 inputs. Without carry ports, only the low eight bits of the sum remain.](../figures/gia-genadder.svg)

## When to use

Compare the default ripple carry depth with alternative prefix structures.

## Quick start

```abc
&genadder -N 8
&ps
```

Example output

```text
Generating 8-bit ripple-carry adder without carry-in and carry-out
adder    : i/o =     16/      8  and =      52  lev =   16 (   9.00)  mem = 0.00 MB
```

## How it works

The default 8-bit design’s `i/o = 16/8` covers two operands and the low 8 sum bits. `-c` adds carry-in and carry-out, and `-h` selects the Huan–Carlsson architecture.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&genadder [-N <num>] [-sbhmcv]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the bit-width of the adder | undefined |
| `-s` | toggles using Sklansky adder | no |
| `-b` | toggles using Brent-Kung adder | no |
| `-h` | toggles using Huan-Carlsson adder | no |
| `-m` | toggles using majority-based M/M adder | no |
| `-c` | toggles using carry-in and carry-out | no |
| `-v` | toggles printing verbose information | no |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L85) · [`Abc_CommandAbc9GenAdder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L909)

Symbols in the handler · [`Gia_ManGenAdder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L911)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
