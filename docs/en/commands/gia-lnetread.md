# `&lnetread`

[简体中文](../../zh/commands/gia-lnetread.md)

Use two files to extract simulation inputs into the second file.

![Source sample file → Extract simulation inputs → Second file of vectors](../figures/gia-lnetread.svg)

## When to use

The single-file path attempts to build a GIA.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&lnetread samples.txt inputs.bin
```

## How it works

In two-file mode, give the first file fixed-width lines of zeros and ones ending in LF. The rightmost bit is input 0, and each input is packed 64 samples per word with zero padding at the end.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&lnetread [-vh] <file> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L101) · [`Abc_CommandAbc9LNetRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1959)

Symbols in the handler · [`Gia_ManReadSimInfoInputs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1962)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
