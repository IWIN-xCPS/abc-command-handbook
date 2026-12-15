# `write_baf`

[简体中文](../../zh/commands/write_baf.md)

Write a BAF network. The help mentions BLIF, but the handler selects IO_FILE_BAF.

![Start with the pilot graph → Write binary BAF → Read back for comparison · Check the reloaded AND count against the original 20. Matching counts alone cannot establish functional equivalence.](../figures/write_baf.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
write_baf case.baf
```

Output files · `case.baf`

## How it works

The writer selects the BAF file type. Read it with `read_baf` and compare against the original 20 ANDs.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
write_baf [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help massage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L153) · [`IoCommandWriteBaf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2441)

Symbols in the handler · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2467)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
