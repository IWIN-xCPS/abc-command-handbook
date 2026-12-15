# `&rex2gia`

[简体中文](../../zh/commands/gia-rex2gia.md)

Compile a regular expression into a sequential AIG whose input symbols drive automaton transitions.

![Regular expression → Encode symbol transitions → Sequential AIG automaton · The first transition consumes a and the next consumes b. The expression ab requires both, in order.](../figures/gia-rex2gia.svg)

## When to use

Build a sequential circuit that recognizes input sequences matching an expression.

## Quick start

```abc
&rex2gia ab
&ps
```

Example output

```text
Input variable order: ab
ab       : i/o =      2/      1  ff =      2  and =       7  lev =    3 (   2.00)  mem = 0.00 MB
```

## How it works

For the expression `ab`, `Input variable order` associates a and b with the two inputs. Each simulation step selects one symbol, and registers track progress through the match.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&rex2gia [-avh] [string]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle ordering input symbols alphabetically | yes |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L154) · [`Abc_CommandAbc9Rex2Gia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3484)

Symbols in the handler · [`Gia_ManRex2Gia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3486)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
