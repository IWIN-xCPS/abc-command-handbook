# `&homoqbf`

[简体中文](../../zh/commands/gia-homoqbf.md)

Build a QBF miter for an encoding problem with a chosen LUT count and size for subsequent quantified solving.

![LUT count and width → Encode candidate functions → QBF miter for solving](../figures/gia-homoqbf.svg)

## When to use

Prepare a quantified check of whether a given LUT budget can realize the encoding.

## Quick start

```abc
&homoqbf -K 2 -N 2
&ps
```

Example output

```text
Generated QBF miter with 8 parameters, 4 functional variables, and 113 AIG nodes.
homoqbf  : i/o =     12/      1  and =     113  lev =   14 (  14.00)  mem = 0.00 MB
```

## How it works

With `-K 2 -N 2` each LUT has 4 truth-table parameters. The reported 8 parameters and 4 functional variables account for all 12 primary inputs.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&homoqbf [-KN num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the LUT size | 2 |
| `-N num` | the number of LUTs | 3 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L92) · [`Abc_CommandAbc9HomoQbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L2090)

Symbols in the handler · [`Gia_Gen2CreateMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L2092)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
