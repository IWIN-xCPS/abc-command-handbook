# `show`

[简体中文](../../zh/commands/show.md)

Send the network to DOT and a viewer. Use write_dot to export graph data without opening a viewer.

![Network nodes → Generate DOT graph → External circuit view](../figures/show.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
show
```

## How it works

Trace edges back from an output to see where branches converge on a shared node.

Graphical views project objects and dependencies onto vertices and edges. Small cones are useful for tracing an output backwards.

## Options

```text
show [-srgfdih]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-r` | toggles ordering nodes in reverse order | yes |
| `-s` | toggles visualization of sequential networks | no |
| `-g` | toggles printing gate names for mapped network | no |
| `-f` | toggles visualizing flop dependency graph | no |
| `-d` | toggles keeping the .dot file used to produce the .ps file | no |
| `-i` | toggles using original AIG object IDs as node labels | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the renderer and graphical environment. Limit the cone before asking a layout engine to process a large design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L122) · [`Abc_CommandShow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1943)

Symbols in the handler · [`Abc_NtkShow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1953) · [`Abc_NtkShowFlopDependency`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1954)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
