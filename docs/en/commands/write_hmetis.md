# `write_hmetis`

[简体中文](../../zh/commands/write_hmetis.md)

Export a hypergraph for hMetis partitioning to study connections crossing partition boundaries.

![Circuit nets → Encode hyperedges → hMetis partitioning input](../figures/write_hmetis.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
write_hmetis case.hgr
```

Output files · `case.hgr`

## How it works

One hyperedge can connect multiple objects, so a high-fanout net can represent all sinks together.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
write_hmetis <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | skip PO as sink explictly | yes |
| `-w` | simulate weight on hyperedges | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the help massage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L169) · [`IoCommandWriteHMetis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3665)

Symbols in the handler · [`Io_WriteHMetis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3711)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
