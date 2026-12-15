# `&genprefix`

[简体中文](../../zh/commands/gia-genprefix.md)

Search for a shallow prefix adder.

![Adder bit positions → Search prefix structures → Shallow carry logic · The extra carry bit preserves the full sum of two unsigned eight-bit values.](../figures/gia-genprefix.svg)

## When to use

At fixed width, vary the fanout bound to study depth and sharing.

## Quick start

```abc
&genprefix -N 8 -I 2
&ps
```

Example output

```text
i/o =     16/      9  and =      81  lev =   10 (   7.33)  mem = 0.00 MB
```

## How it works

Two unsigned 8-bit values can sum to 510, which takes 9 bits. The example’s `i/o = 16/9` includes the extra carry bit.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&genprefix [-NFSIR <num>] [-dmov]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the bit-width of the adder | 8 |
| `-F num` | the limit on the fanout count | 4 |
| `-S num` | the random seed used to randomize search | 0 |
| `-I num` | the number of iterations to find the smallest prefix tree | 1 |
| `-R num` | the delay relaxation (the max allowed level increase over log2(N)) | 0 |
| `-d` | toggles dumping the adder in Verilog | no |
| `-m` | toggles dumping the miter in Verilog | no |
| `-o` | toggles using additional optimization | no |
| `-v` | toggles printing verbose information | no |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L86) · [`Abc_CommandAbc9GenPrefix`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L985)

Symbols in the handler · [`Gia_ManDupFromArray`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L987)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
