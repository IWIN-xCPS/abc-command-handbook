# `&putontop`

[简体中文](../../zh/commands/gia-putontop.md)

Stack AIG files into a single graph. Check that outputs of one layer match the inputs of the next.

![Ordered AIG files → Wire outputs to next inputs → One stacked graph](../figures/gia-putontop.svg)

## When to use

Build a larger test circuit by feeding the outputs of one stage into the next.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&putontop stage1.aig stage2.aig
```

## How it works

If the next stage needs more inputs, the pass adds external inputs. Extra signals become outputs when fewer are needed, and all connections follow position regardless of names.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&putontop [-vh] <file[1]> <file[2]> ... <file[N]>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L169) · [`Abc_CommandAbc9PutOnTop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4926)

Symbols in the handler · [`Gia_GenPutOnTop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4928)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
