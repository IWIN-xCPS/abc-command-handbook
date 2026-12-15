# `&read_gig`

[简体中文](../../zh/commands/gia-read_gig.md)

Read a GIG design into the GIA workspace.

![GIG design → Decode graph → GIA workspace](../figures/gia-read_gig.svg)

## When to use

Inspect the interface and size with &ps.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read_gig input.gig
&ps
```

## How it works

After a successful read the GIA manager owns the graph. Check ports, ANDs and registers with `&ps`.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&read_gig [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | prints the command summary | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L141) · [`IoCommandReadGig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1773)

Symbols in the handler · [`Gia_ManReadGig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1775)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
