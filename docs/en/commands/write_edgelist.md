# `write_edgelist`

[简体中文](../../zh/commands/write_edgelist.md)

Export connections as an edge list for degree or reachability analyses.

![Network connections → List endpoint pairs → Edge list for graph tools](../figures/write_edgelist.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
write_edgelist edges.txt
```

Output files · `edges.txt`

Example output

```text
WriteEdgelist (Verilog-to-PyG @ https://github.com/ycunxi/Verilog-to-PyG) starts writing to edges.txt.
```

## How it works

A signal with multiple consumers contributes multiple edges. Keep edge direction to distinguish drivers from loads.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
write_edgelist [-N] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N` | toggle keeping original naming of the netlist in edgelist (default=False) | — |
| `-h` | print the help massage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L165) · [`IoCommandWriteEdgelist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3532)

Symbols in the handler · [`Io_WriteEdgelist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3567)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
