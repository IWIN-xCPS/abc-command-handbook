# `buffer`

[简体中文](../../zh/commands/buffer.md)

Resize cells and insert buffers using Liberty delay and load information. Bound fanout to control large driver trees.

![High fanout driver → Check Liberty loads → Sized buffer tree](../figures/buffer.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
buffer
stime
```

## How it works

Dividing a heavy load among buffers reduces the original driver’s load but adds stages. A sizing-only run with `-s` helps isolate the benefit of adding buffers.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
buffer [-GSN num] [-sbpcvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-G <num>` | target gain percentage | 300 |
| `-S <num>` | target slew in picoseconds | 100 |
| `-N <num>` | the maximum fanout count | 10 |
| `-s` | toggle performing only sizing | no |
| `-b` | toggle using buffers instead of inverters | yes |
| `-p` | toggle buffering primary inputs | no |
| `-c` | toggle using wire-loads if specified | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing more verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L117) · [`Scl_CommandBuffer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1160)

Symbols in the handler · [`Abc_SclComputeAverageSlew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1167) · [`Abc_SclHasDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1253) · [`Abc_SclBufferingPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1259)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
