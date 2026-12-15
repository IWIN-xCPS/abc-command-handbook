# `print_gs`

[简体中文](../../zh/commands/print_gs.md)

Use the Liberty library to report mapped gate sizes and compare the distribution before and after resizing.

![Mapped gates → Look up Liberty sizes → Drive strength distribution](../figures/print_gs.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
print_gs
```

## How it works

The `Cell size` groups follow size order in the library. The `Count` percentage uses total gate count and the `Area` percentage uses total area, highlighting rare but costly sizes.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_gs [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help massage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L112) · [`Scl_CommandPrintGS`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L789)

Symbols in the handler · [`Abc_SclPrintGateSizes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L821)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [Glossary](../glossary.md)
