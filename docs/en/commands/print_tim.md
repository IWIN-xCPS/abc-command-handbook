# `print_tim`

[简体中文](../../zh/commands/print_tim.md)

Inspect the timing manager attached to the GIA. Verbose mode also reports box-copy information.

![GIA → Attached timing manager → Box copies with -v](../figures/print_tim.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read boxed.aig
print_tim -v
```

## How it works

The GIA can lack a timing manager even with Liberty loaded for the ordinary network. On `does not have a timing manager`, check whether the imported graph carried timing data for box boundaries.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
print_tim [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles enabling of verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L70) · [`If_CommandPrintTim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L598)

Symbols in the handler · [`Tim_ManPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L627) · [`Tim_ManPrintBoxCopy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L629)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
