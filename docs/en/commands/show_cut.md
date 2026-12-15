# `show_cut`

[简体中文](../../zh/commands/show_cut.md)

Draw the cut around a named node to inspect which boundary signals determine its value.

![Named root → Locate cut boundary → View determining signals](../figures/show_cut.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
show_cut match
```

## How it works

Cut leaves intercept all paths from the root to inputs. Fixing their values determines the root. Internal names can disappear after `strash`. The example uses the retained output name `match`. Check its driver with `print_io match` first.

Graphical views project objects and dependencies onto vertices and edges. Small cones are useful for tracing an output backwards.

## Options

```text
show_cut [-N <num>] [-C <num>] [-h] <node>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the max size of the cut to be computed | 10 |
| `-C <num>` | the max support of the containing cone | 1000000000 |
| `-h` | print the command usage | — |

## Pitfalls

Check the renderer and graphical environment. Limit the cone before asking a layout engine to process a large design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L124) · [`Abc_CommandShowCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2141)

Symbols in the handler · [`Abc_NodeShowCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2148) · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2204)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
