# `show_bdd`

[简体中文](../../zh/commands/show_bdd.md)

Visualize global binary decision diagrams of output functions with an external viewer. Start small and check variable order.

![Output functions → Build global BDDs → Decision graph in viewer](../figures/show_bdd.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_truth 8
show_bdd
```

## How it works

Each decision follows a zero or one branch for its variable. Variable ordering can substantially change graph size.

Graphical views project objects and dependencies onto vertices and edges. Small cones are useful for tracing an output backwards.

## Options

```text
show_bdd [-cgrwh] <node>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle visualizing BDD with complemented edges | no |
| `-g` | toggle visualizing the global BDDs of primary outputs | no |
| `-r` | toggles dynamic variable reordering | yes |
| `-w` | toggles printing width profile of the node's BDD | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the renderer and graphical environment. Limit the cone before asking a layout engine to process a large design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L123) · [`Abc_CommandShowBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2031)

Symbols in the handler · [`Abc_NodeShowBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2035) · [`Abc_NtkShowBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2036) · [`Abc_NtkBddDecExplore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2037) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2072) · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2091)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`read_truth`](read_truth.md) · [Glossary](../glossary.md)
