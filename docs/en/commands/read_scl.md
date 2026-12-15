# `read_scl`

[简体中文](../../zh/commands/read_scl.md)

Load an extracted SCL library and restore its mapping model to reuse previously parsed Liberty data.

![Extracted SCL file → Restore cell data → Reusable mapping model](../figures/read_scl.svg)

## When to use

Reload a library you already converted for repeated use.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_scl cells.scl
print_lib
```

## How it works

After loading, the command reinstalls GENLIB and transfers cell IDs. The `-d` option also writes a `_temp.lib` text file for inspecting what the binary contained.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
read_scl [-dh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | toggle dumping the parsed library into file "*_temp.lib" | no |
| `-h` | prints the command summary | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L109) · [`Scl_CommandReadScl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L575)

Symbols in the handler · [`Abc_SclReadFromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L609) · [`Abc_SclLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L615) · [`Abc_SclWriteLiberty`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L617) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L617) · [`Abc_SclInstallGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L621)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [Glossary](../glossary.md)
