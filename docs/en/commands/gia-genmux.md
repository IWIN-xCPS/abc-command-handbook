# `&genmux`

[简体中文](../../zh/commands/gia-genmux.md)

Specify a multiplexer tree by control count or grouping string.

![Three selection stages → Two groups of four → One result from eight · Each choice bit halves the remaining candidates. Three bits select one of eight data inputs.](../figures/gia-genmux.svg)

## When to use

Three control bits select one of eight data inputs.

## Quick start

```abc
&genmux -K 3
&ps
```

Example output

```text
Generated a 8:1 MUX with the following groups: 111
mux      : i/o =     11/      1  and =      21  lev =    6 (   6.00)  mem = 0.00 MB
```

## How it works

The group string `111` uses three one-bit selection stages to narrow eight data lines to four, then two, then one. Counting the control bits gives 11 inputs.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&genmux [-K <num>] [-vh] <string>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the number of control inputs | undefined |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L91) · [`Abc_CommandAbc9GenMux`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2308)

Symbols in the handler · [`Gia_ManGenMux`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2310) · [`Wlc_NtkMuxTreeString`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2341)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
