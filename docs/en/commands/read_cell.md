# `read_cell`

[简体中文](../../zh/commands/read_cell.md)

Load an IF cell description file into the session and inspect the result with `print_cell`.

![Cell description rows → Parse function and delays → IF cell library](../figures/read_cell.svg)

## When to use

Give the IF mapper your own cell functions, areas and delays.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_cell target.cell
print_cell
```

## How it works

Each row contains a cell ID, a function descriptor without spaces, area and integer delays for the inputs. The reader warns if the number of delays differs from the inferred input count.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
read_cell [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles enabling of verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L64) · [`If_CommandReadCell`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L267)

Symbols in the handler · [`If_LibCellFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L305) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L313) · [`If_LibCellRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L320)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [Glossary](../glossary.md)
