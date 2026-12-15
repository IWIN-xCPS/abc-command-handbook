# `&genlutcas`

[简体中文](../../zh/commands/gia-genlutcas.md)

Construct a miter for LUT cascade synthesis.

![Target function → Model a LUT cascade → Miter for synthesis](../figures/gia-genlutcas.svg)

## When to use

The inputs must exceed one LUT’s capacity and still fit the full cascade.

## Quick start

```abc
&genlutcas -N 5 -M 2 -K 3 -S 1
&ps
```

Example output

```text
cde_ab   : i/o =     21/      1  and =      42  lev =   12 (  12.00)  mem = 0.00 MB
```

## How it works

Each of the two three-input LUTs needs 8 truth-table bits. Those 16 configuration bits plus 5 function inputs explain the 21 in `i/o = 21/1`.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&genlutcas [-NMKS num] [-P str] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of primary inputs | 0 |
| `-M num` | the number of LUTs | 2 |
| `-K num` | the LUT size | 6 |
| `-S num` | the random seed | 0 |
| `-P str` | Specify a variable permutation such as `abcd_aef` for `S44` | unused |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L86) · [`Abc_CommandAbc9GenLutCas`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1869)

Symbols in the handler · [`Gia_ManGenLutCas`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1871) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1953)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
