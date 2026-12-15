# `&read_mm`

[简体中文](../../zh/commands/gia-read_mm.md)

Read a mapped network and convert it to GIA. The unprefixed read_mm targets the ordinary network.

![Mapped file → Convert cell network → GIA workspace](../figures/gia-read_mm.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`write_mm`](write_mm.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
write_mm cells.mm
&read_mm cells.mm
&ps
```

Output files · `cells.mm`

Example output

```text
mapped   : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=3)  :  lut =     11  edge =      26  lev =    4 (3.33)  mem = 0.00 MB
```

## How it works

The reader goes from a mapped network through an AIG to GIA. This case has 10 inputs, 3 outputs and 20 ANDs after conversion.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&read_mm [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | prints the command summary | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L147) · [`IoCommandReadMMGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2130)

Symbols in the handler · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2152) · [`Abc_NtkAigToGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2153)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [`write_mm`](write_mm.md) · [Glossary](../glossary.md)
