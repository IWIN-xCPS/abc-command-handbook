# `%show`

[简体中文](../../zh/commands/word-show.md)

Visualize the word-level data flow with external graph tools before expanding individual bits.

![Word operators → Plot dependencies → External graph viewer](../figures/word-show.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%read examples/flows/and.v
%show
```

## How it works

Extract the target output cone first and follow a data word through successive operators.

Graphical views project objects and dependencies onto vertices and edges. Small cones are useful for tracing an output backwards.

## Options

```text
%show [-mh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-m` | toggle showing memory subsystem | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the renderer and graphical environment. Limit the cone before asking a layout engine to process a large design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L97) · [`Abc_CommandShow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1671)

Symbols in the handler · [`Wlc_NtkShow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1673) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1674) · [`Wlc_NtkCollectMemory`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1699)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`%read`](word-read.md) · [Glossary](../glossary.md)
