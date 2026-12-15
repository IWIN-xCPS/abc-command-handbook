# `dump_genlib`

[简体中文](../../zh/commands/dump_genlib.md)

Derive a GENLIB file from the current SCL library using slew and gain settings to reuse a simplified gate cost model.

![SCL timing tables → Apply slew and gain → Simplified GENLIB file](../figures/dump_genlib.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
dump_genlib derived.genlib
```

## How it works

The default `-M 4` skips classes with fewer than four members. If a small library exports fewer gates than expected, check the variants per class before lowering the threshold.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
dump_genlib [-SG float] [-M num] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S float` | the slew parameter used to generate the library | 0.00 |
| `-G float` | the gain parameter used to generate the library | 200.00 |
| `-M num` | skip gate classes whose size is less than this | 4 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L111) · [`Scl_CommandDumpGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L702)

Symbols in the handler · [`Abc_SclDumpGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L763)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [Glossary](../glossary.md)
