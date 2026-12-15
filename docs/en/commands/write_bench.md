# `write_bench`

[简体中文](../../zh/commands/write_bench.md)

Export a BENCH gate description. Check inversions and constants when reading it back.

![Logic network → Describe gate connections → BENCH netlist](../figures/write_bench.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `wb`

## Quick start

```abc
read examples/pilot.blif
strash
write_bench case.bench
```

Output files · `case.bench`

## How it works

The logic is expressed as supported gate connections. The recovered gate count can differ from the original multi-input node count.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
write_bench [-lh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | toggle using LUTs in the output | yes |
| `-h` | print the help massage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L157) · [`IoCommandWriteBench`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2661)

Symbols in the handler · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2693) · [`Abc_NtkToNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2697) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2698) · [`Io_WriteBenchLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2699)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
