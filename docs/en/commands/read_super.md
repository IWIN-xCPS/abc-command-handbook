# `read_super`

[简体中文](../../zh/commands/read_super.md)

Load precomputed supergate matches after reading the base GENLIB cells that form their gate trees.

![Supergate library → Link base GENLIB gates → Precomputed matches](../figures/read_super.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md)

Aliases and shortcuts · `rsup = read_super mcnc5_old.super`

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_genlib cells.genlib
read_super cells.super
```

## How it works

Use `-e` for an exclusion list when only a few base gates are unwanted. The new supergate library replaces the old one only after successful construction.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
read_super [-ovh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-e file` | file contains list of genlib gates to exclude | — |
| `-o` | toggles the use of old file format | new |
| `-v` | toggles enabling of verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L50) · [`Map_CommandReadLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L82)

Symbols in the handler · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L134) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L138) · [`Map_SuperLibCreate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L152) · [`Map_SuperLibFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L161)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [Glossary](../glossary.md)
