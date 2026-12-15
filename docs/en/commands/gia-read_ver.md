# `&read_ver`

[简体中文](../../zh/commands/gia-read_ver.md)

Read a hierarchical Verilog netlist and flatten module boundaries into a GIA for structural designs.

![Structural Verilog → Flatten module instances → Build GIA logic](../figures/gia-read_ver.svg)

## When to use

Inspect the flattened logic of a hierarchical Verilog netlist in GIA.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read_ver hierarchical.v
&ps
```

## How it works

The reader chooses the netlist parser by file type and releases the temporary netlist after flattening. Inspect `&ps` because `print_stats` in the ordinary workspace can still show the preceding design.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&read_ver [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles additional verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L96) · [`Abc_CommandAbc9ReadVer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L825)

Symbols in the handler · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L863) · [`Io_ReadNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L870) · [`Abc_NtkFlattenHierarchyGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L876)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
