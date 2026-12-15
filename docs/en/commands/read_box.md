# `read_box`

[简体中文](../../zh/commands/read_box.md)

Load box definitions for timing and mapping across block boundaries. Select the extended reader for the extended format.

![Box descriptions → Parse pins and timing arcs → Box library in memory](../figures/read_box.svg)

## When to use

Supply descriptions of module boundaries that mapping and timing analysis must preserve.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_box blocks.box
print_box
```

## How it works

An ordinary record begins with name, ID, type and input/output counts. For a `.box` header use `-e` and check that the delay table has one entry per input/output pair.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
read_box [-evh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-e` | toggles reading extended format | no |
| `-v` | toggles enabling of verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L67) · [`If_CommandReadBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L404)

Symbols in the handler · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L449) · [`If_LibBoxRead2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L457) · [`If_LibBoxRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L457) · [`If_LibBoxFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L464)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
