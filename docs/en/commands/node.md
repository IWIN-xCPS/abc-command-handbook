# `node`

[简体中文](../../zh/commands/node.md)

Extract one node’s local function with its immediate fanins as the interface. Use `cone` to retain upstream logic.

![Selected node → Cut at direct fanins → Isolated local function](../figures/node.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
node parity
print_stats
```

Example output

```text
parity                        : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     2  lev = 1
```

## How it works

The immediate inputs of `parity` are `k` and `cd_xor`. The original parity depends on three bits, yet this isolated node has two inputs.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
node [-h] <name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L128) · [`Abc_CommandNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1677)

Symbols in the handler · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1715) · [`Abc_NtkCreateFromNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1722)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
