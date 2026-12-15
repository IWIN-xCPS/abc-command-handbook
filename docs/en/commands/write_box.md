# `write_box`

[简体中文](../../zh/commands/write_box.md)

Save the current box library separately so another session can restore the block boundary models.

![Active box library → Serialize delay tables → Ordinary box file](../figures/write_box.svg)

## When to use

Before running the example · [`read_box`](read_box.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_box blocks.box
write_box copy.box
```

## How it works

The writer uses the same ordinary format as `print_box`. Keep the source if it was loaded with `-e`, since extended flags such as `seq` and `outer` are absent from this export.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
write_box [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles enabling of verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L69) · [`If_CommandWriteBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L543)

Symbols in the handler · [`If_LibBoxWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L574)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_box`](read_box.md) · [Glossary](../glossary.md)
