# `print_buf`

[简体中文](../../zh/commands/print_buf.md)

Inspect buffer trees in a mapped network with Liberty timing to see how high-fanout signals are distributed across stages.

![High fanout net → Trace buffer stages → Load distribution](../figures/print_buf.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`buffer`](buffer.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
buffer
print_buf
```

## How it works

The report starts at non-buffer roots and lists trees containing more than three downstream buffers. Small trees can be omitted, so even an empty report can come from a buffered design.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_buf [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L123) · [`Scl_CommandPrintBuf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1949)

Symbols in the handler · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1978) · [`Abc_SclHasDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1983) · [`Abc_SclPrintBuffers`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1989)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [`buffer`](buffer.md) · [Glossary](../glossary.md)
