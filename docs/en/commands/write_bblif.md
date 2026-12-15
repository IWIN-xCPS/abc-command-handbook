# `write_bblif`

[简体中文](../../zh/commands/write_bblif.md)

Encode the network as binary BLIF. Save a text BLIF alongside it for human inspection.

![Logic network → Encode binary records → Binary BLIF file](../figures/write_bblif.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
write_bblif case.bblif
```

Output files · `case.bblif`

## How it works

Check `case.bblif` with `read_bblif`. Renaming a binary file to a text suffix will not convert it.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
write_bblif [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help massage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L154) · [`IoCommandWriteBblif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2489)

Symbols in the handler · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2515)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [Glossary](../glossary.md)
