# `write_jsonc`

[简体中文](../../zh/commands/write_jsonc.md)

Export a cell-mapped network in JSONC form to inspect instances and wiring.

![Cell-mapped network → Emit instances and wires → JSONC netlist](../figures/write_jsonc.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
write_jsonc cells.json
```

Output files · `cells.json`

## How it works

The export carries mapped cell data. Read it with the same library and `read_jsonc` to compare gate statistics.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
write_jsonc [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help message | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L180) · [`IoCommandWriteJsonC`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4494)

Symbols in the handler · [`Jsonc_WriteTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4496)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
