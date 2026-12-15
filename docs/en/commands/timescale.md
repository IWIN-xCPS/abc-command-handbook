# `timescale`

[简体中文](../../zh/commands/timescale.md)

Rescale timing information already on the ordinary network. The design needs an attached timing manager.

![Existing timing data → Apply scale factor → Rescaled times](../figures/timescale.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read timed.blif
timescale -T 0.5
```

## How it works

The setting `-T 0.5` halves input arrivals and output required times for both rising and falling transitions. Applying it twice leaves one quarter of the original values.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
timescale [-T float] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T float` | multiplicative factor | 0.010000 |
| `-h` | print the command usage | — |
| `-v` | **Help only**. toggles verbose output | no |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L86) · [`Abc_CommandTimeScale`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1535)

Symbols in the handler · [`Abc_NtkTimeScale`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1537)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
