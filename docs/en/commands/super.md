# `super`

[简体中文](../../zh/commands/super.md)

Enumerate bounded gate trees from a GENLIB file to precompute supergates.

![GENLIB cells → Enumerate bounded trees → Supergate library](../figures/super.svg)

## When to use

Cap inputs, levels and candidate count to limit the search.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
super -I 3 -L 2 -N 100 cells.genlib
```

## How it works

For example, cascading two two-input ANDs produces a three-input tree of depth two. The settings `-I 3 -L 2` admit this candidate, while `-N` limits how many candidates the enumeration considers.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
super [-ILNT num] [-DA float] [-E file] [-sovh] <genlib_file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the max number of supergate inputs | 5 |
| `-L num` | the max number of levels of gates | 2 |
| `-N num` | the limit on the number of considered supergates | 0 |
| `-T num` | the approximate runtime limit in seconds | 0 |
| `-D float` | the max delay of the supergates | 0.00 |
| `-A float` | the max area of the supergates | 0.00 |
| `-E file` | file contains list of genlib gates to exclude | — |
| `-s` | toggle the use of inverters at the inputs | no |
| `-o` | toggle dumping the supergate library in old format | no |
| `-v` | enable verbose output | no |
| `-h` | print the help message | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L50) · [`Super_CommandSupergates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L150)

Symbols in the handler · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L258) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L262) · [`Mio_LibraryRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L270) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L278) · [`Mio_LibraryReadName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L278)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [Glossary](../glossary.md)
