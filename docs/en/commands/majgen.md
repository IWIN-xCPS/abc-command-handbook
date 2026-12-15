# `majgen`

[简体中文](../../zh/commands/majgen.md)

Enumerate majority networks up to a variable bound.

![Variable limit -N → Enumerate majority networks → Optional function dump](../figures/majgen.svg)

## When to use

Optionally dump generated functions for offline analysis.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
majgen -N 5
```

## How it works

Here `-N 5` bounds the number of variables considered. To prescribe the number of three-input majority gates, see `-N` on `majexact`.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
majgen [-N <num>] [-dvh]>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the maximum number of variables | 8 |
| `-d` | toggle dumping functions into a file | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L80) · [`Abc_CommandMajGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2495)

Symbols in the handler · [`Gem_Enumerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2497)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
