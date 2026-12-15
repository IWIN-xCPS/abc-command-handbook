# `&window`

[简体中文](../../zh/commands/gia-window.md)

Build a local window supported by the listed node IDs. Recheck object numbers after rebuilding the graph.

![Selected node IDs → Set local window boundaries → Extract neighborhood](../figures/gia-window.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&window 1 2 3
```

## How it works

Boundary leaves supply local inputs for analyzing the window. Resolve the root ID again after rebuilding the graph. The example reports `3 inputs, 5 internal nodes, and 2 outputs`, distinguishing the boundary size from the internal logic.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&window [-vh] <node1> <node2> ... <nodeN>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L170) · [`Abc_CommandAbc9Window`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4985)

Symbols in the handler · [`Gia_ManDupWindow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4987) · [`Gia_ManExploreCutsTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L5013)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
