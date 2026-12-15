# `read_fins`

[简体中文](../../zh/commands/read_fins.md)

Read fanin data into the existing network's vFins field. Load the matching network first.

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
read_fins inputs.fins
```

## How it works

Fanin data attaches to existing nodes. After rebuilding, IDs from an older file can refer to different objects.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
read_fins [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | enable verbose output | no |
| `-h` | prints the command summary | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L133) · [`IoCommandReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1217)

Symbols in the handler · [`Io_ReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1219)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [Glossary](../glossary.md)
