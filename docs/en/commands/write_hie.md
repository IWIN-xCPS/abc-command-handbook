# `write_hie`

[简体中文](../../zh/commands/write_hie.md)

Write the current network using an original hierarchical design to supply module boundaries and interfaces.

![Current logic → Reuse original hierarchy → Hierarchical netlist](../figures/write_hie.svg)

## When to use

Aliases and shortcuts · `wh`

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
write_hie orig.v result.v
```

## How it works

The original file supplies module and instance boundaries while the current network supplies updated logic. Their interfaces must correspond.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
write_hie [-h] <orig> <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-m` | toggle reading mapped Verilog for &lt;orig> | no |
| `-h` | print the help massage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L150) · [`IoCommandWriteHie`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2242)

Symbols in the handler · [`Io_WriteHie`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2274)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [Glossary](../glossary.md)
