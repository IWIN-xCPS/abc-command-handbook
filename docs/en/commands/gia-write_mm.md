# `&write_mm`

[简体中文](../../zh/commands/gia-write_mm.md)

Convert a cell-mapped GIA into a network and write a mapped file. A LUT cover alone does not supply the required cells.

![Cell-mapped GIA → Rebuild cell network → Mapped file](../figures/gia-write_mm.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&nf`](gia-nf.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get
&nf
&write_mm cells.mm
```

Output files · `cells.mm`

## How it works

The writer checks for cell mapping. LUT coverage alone lacks target cell and pin assignments.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&write_mm [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help message | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L183) · [`IoCommandWriteMMGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4644)

Symbols in the handler · [`Abc_NtkFromCellMappedGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4646) · [`Abc_NtkWriteToFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4647) · [`Gia_ManHasCellMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4669)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&nf`](gia-nf.md) · [Glossary](../glossary.md)
