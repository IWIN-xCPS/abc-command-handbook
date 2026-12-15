# `&read_cblif`

[简体中文](../../zh/commands/gia-read_cblif.md)

Collapse CBLIF hierarchy into a single AIG.

![CBLIF hierarchy → Collapse module boundaries → Single AND-inverter graph](../figures/gia-read_cblif.svg)

## When to use

Name an entry module when a file contains several modules.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read_cblif design.cblif
&ps
```

## How it works

The argument in `-M block` names a model inside the file. When selecting a submodule, compare the input and output counts in `&ps` with that module’s interface.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&read_cblif [-M name] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | module name to collapse | &lt;root_module> |
| `-v` | toggles additional verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L94) · [`Abc_CommandAbc9ReadCBlif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L672)

Symbols in the handler · [`Abc_NtkHieCecTest2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L674) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L720)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
