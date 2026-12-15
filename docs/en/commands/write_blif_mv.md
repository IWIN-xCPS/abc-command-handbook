# `write_blif_mv`

[简体中文](../../zh/commands/write_blif_mv.md)

Export BLIF-MV for interchange with tools that handle multivalued netlists.

![Network functions → Encode multivalued logic → BLIF-MV netlist](../figures/write_blif_mv.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
write_blif_mv case.mv
```

Output files · `case.mv`

## How it works

Inspect variable domains and table entries. A multivalued variable may need several binary signals after encoding.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
write_blif_mv [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help massage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L156) · [`IoCommandWriteBlifMv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2613)

Symbols in the handler · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2639)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [Glossary](../glossary.md)
