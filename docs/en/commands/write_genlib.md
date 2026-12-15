# `write_genlib`

[简体中文](../../zh/commands/write_genlib.md)

Export the current GENLIB library, optionally selecting minimum-area gates. Use `-g` for Verilog to inspect gate functions.

![Active GENLIB → Select gates for export → GENLIB or Verilog with -g](../figures/write_genlib.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md)

Aliases and shortcuts · `write_library`

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
write_genlib copy.genlib
```

Output files · `copy.genlib`

Example output

```text
The current genlib library is written into file "copy.genlib".
```

## How it works

The `-g` flag selects Verilog output explicitly. For a file that `read_genlib` can load again, keep the default `GATE` and `PIN` record format.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
write_genlib [-agvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggles writing min-area gates | no |
| `-g` | toggles writing the library in Verilog | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L203) · [`Mio_CommandWriteGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L529)

Symbols in the handler · [`Mio_WriteLibraryVerilog`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L581) · [`Mio_WriteLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L583)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [Glossary](../glossary.md)
