# `&gensorter`

[简体中文](../../zh/commands/gia-gensorter.md)

Generate a pairwise sorting network.

![Unordered inputs → Compare and swap in pairs → Sorted outputs](../figures/gia-gensorter.svg)

## When to use

`-K` is the base-two logarithm of the input count, so 3 gives eight inputs.

## Quick start

```abc
&gensorter -K 3
&ps
```

Example output

```text
sorter   : i/o =      8/      8  and =      38  lev =    6 (   5.25)  mem = 0.00 MB
```

## How it works

A Boolean comparator obtains the two ordered values with AND and OR. Each comparison preserves the number of ones, so three ones in the input yield exactly three ones in the sorted output.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&gensorter [-K <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the base-2 log of the number of inputs | undefined |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L83) · [`Abc_CommandAbc9GenSorter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L765)

Symbols in the handler · [`Gia_ManGenSorter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L767) · [`Abc_CommandAbc9GenComp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L797)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
