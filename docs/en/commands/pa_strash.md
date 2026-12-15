# `pa_strash`

[简体中文](../../zh/commands/pa_strash.md)

Convert a placed cell network into a hashed AIG whose new nodes inherit the centers of their source cells.

![Placed cells → Hash AND nodes → Inherit cell centers](../figures/pa_strash.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`pa_place`](pa_place.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
pa_place
pa_strash
pa_stats
```

Example output

```text
pa_stats: nodes = 20  HPWL = 37.941  overflow = 0.2206
```

## How it works

A library cell can expand into several ANDs that start at the same location. The resulting `nodes = 20` counts graph nodes and cannot recover the original cell count.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
pa_strash [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L389) · [`Pa_CommandStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L322)

Symbols in the handler · [`Pa_ManHasPlacement`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L337) · [`Pa_ManBeginMappedUnmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L338) · [`Pa_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L343) · [`Pa_ManAbortMappedUnmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L346) · [`Pa_ManFinishMappedUnmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L350)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [Glossary](../glossary.md)
