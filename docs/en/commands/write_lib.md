# `write_lib`

[简体中文](../../zh/commands/write_lib.md)

Serialize the in-memory Liberty library as text to inspect the cell information retained by ABC.

![In-memory Liberty → Serialize retained cells → Liberty text](../figures/write_lib.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
write_lib exported.lib
```

## How it works

The export reflects the cell properties currently in memory. For example, after `read_lib -u` sets all cell areas to one, the written library carries those modified areas.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
write_lib [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help massage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L106) · [`Scl_CommandWriteLib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L369)

Symbols in the handler · [`Abc_SclWriteLiberty`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L403)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [Glossary](../glossary.md)
