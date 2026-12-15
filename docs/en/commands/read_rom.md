# `read_rom`

[简体中文](../../zh/commands/read_rom.md)

Convert a ROM table to PLA and load it as logic.

![ROM data → Convert to PLA rows → Loaded logic network](../figures/read_rom.svg)

## When to use

Check for a colliding intermediate filename first.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_rom table.rom
```

## How it works

The intermediate PLA uses address bits as inputs and data bits as outputs. Confirm word width and address order.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
read_rom [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | prints the command summary | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L145) · [`IoCommandReadRom`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2018)

Symbols in the handler · [`Io_TransformROM2PLA`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2020) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2052) · [`Extra_FileNameGeneric`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2057)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [Glossary](../glossary.md)
