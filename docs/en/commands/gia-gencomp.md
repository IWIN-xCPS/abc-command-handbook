# `&gencomp`

[简体中文](../../zh/commands/gia-gencomp.md)

Generate a circuit testing `a > b` at a chosen width.

![Four-bit operands → Unsigned comparison → Signed comparison · Reading 1111 as unsigned gives 15. As a signed four-bit value it is −1, reversing the comparison with 0.](../figures/gia-gencomp.svg)

## When to use

Options include signed comparison and interleaved inputs.

## Quick start

```abc
&gencomp -K 4
&ps
```

Example output

```text
comp     : i/o =      8/      1  and =      13  lev =    5 (   5.00)  mem = 0.00 MB
```

## How it works

Four-bit `1111` represents unsigned 15 or signed −1. Comparing it against `0000` changes the greater-than result from true to false under `-s`.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&gencomp [-K <num>] [-isvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the bitwidth of the inputs | 4 |
| `-i` | toggles using interleaved variable ordering | no |
| `-s` | toggles generating signed comparator | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L82) · [`Abc_CommandAbc9GenComp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L696)

Symbols in the handler · [`Gia_ManDupGenComp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L698)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
