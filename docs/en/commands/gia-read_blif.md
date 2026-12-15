# `&read_blif`

[简体中文](../../zh/commands/gia-read_blif.md)

Build a GIA through the hierarchical BLIF reader and inspect the resulting size of a design with submodels.

![Hierarchical BLIF → Expand submodel instances → Inspect flattened GIA](../figures/gia-read_blif.svg)

## When to use

Inspect the size of a flattened BLIF design that contains submodels.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read_blif hierarchical.blif
&ps
```

## How it works

This reader requires hierarchy data and asserts that the top network has no latches. For a flat, single-model BLIF use `read`, `strash` and `&get`.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&read_blif [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles additional verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L93) · [`Abc_CommandAbc9ReadBlif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L602)

Symbols in the handler · [`Abc_NtkHieCecTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L604) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L640)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
