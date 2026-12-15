# `read_lib`

[简体中文](../../zh/commands/read_lib.md)

Load a standard-cell library so ABC knows which gates are available, their area and their timing.

![Liberty text → Parse cells and timing → Area and delay models](../figures/read_lib.svg)

## When to use

Load the Liberty library for your target technology before estimating area or timing after standard-cell mapping.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
print_lib
```

## How it works

This revision needs at least three cell classes before installing a new library. Several drive variants can share one class, so a library with only three inverter sizes still fails the check.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
read_lib [-SG float] [-M num] [-dnuvwmpash] [-X cell_name] <file> [file2]
```

Pass one filename to load a single library. The second file is optional.

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S float` | the slew parameter used to generate the library | 0.00 |
| `-G float` | the gain parameter used to generate the library | 0.00 |
| `-M num` | skip gate classes whose size is less than this | 0 |
| `-X name` | adds name to the list of cells ABC shouldn't use. Flag can be passed multiple times | — |
| `-d` | toggle dumping the parsed library into file "*_temp.lib" | no |
| `-n` | toggle replacing gate/pin names by short strings | no |
| `-u` | toggle setting unit area for all cells | no |
| `-v` | toggle writing verbose information | yes |
| `-w` | toggle writing information about skipped gates | no |
| `-m` | toggle merging library with exisiting library | no |
| `-p` | toggle using prefix for the cell names | no |
| `-a` | toggle reading all cells when using gain-based modeling | no |
| `-s` | toggle skipping cells with two outputs | no |
| `-h` | prints the command summary | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L105) · [`Scl_CommandReadLib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L177)

Symbols in the handler · [`Scl_ReadLibraryFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L279) · [`Abc_SclLibFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L283) · [`Abc_SclMergeLibraries`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L287) · [`Abc_SclLibClassNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L309) · [`Abc_SclLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L315)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [Glossary](../glossary.md)
