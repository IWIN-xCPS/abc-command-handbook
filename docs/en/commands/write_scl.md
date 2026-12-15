# `write_scl`

[简体中文](../../zh/commands/write_scl.md)

Save parsed Liberty data as an SCL library file for later restoration with `read_scl`.

![Parsed Liberty model → Store extracted data → SCL file for read_scl](../figures/write_scl.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
write_scl cached.scl
```

## How it works

The `write_scl` command serializes the library as binary data. For inspecting cell functions or comparing text, export a companion file with `write_lib` from the same session.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
write_scl [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help massage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L110) · [`Scl_CommandWriteScl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L646)

Symbols in the handler · [`Abc_SclWriteScl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L680)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [Glossary](../glossary.md)
