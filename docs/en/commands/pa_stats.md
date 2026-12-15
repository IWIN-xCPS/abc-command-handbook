# `pa_stats`

[简体中文](../../zh/commands/pa_stats.md)

Report estimated half-perimeter wirelength and density overflow to assess wiring and crowding after restructuring.

![Pins on one net → Measure its bounding box → Add width and height · A net spanning 5 units horizontally and 3 vertically contributes 8 to HPWL. This is a wirelength estimate before routing.](../figures/pa_stats.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`pa_place`](pa_place.md)

## Quick start

```abc
read examples/pilot.blif
strash
pa_place
pa_stats
```

Example output

```text
pa_stats: nodes = 20  HPWL = 46.248  overflow = 0.0990
```

## How it works

For one net, HPWL adds the width and height of the rectangle enclosing its pins. Spans of five and three units contribute eight, while routing around obstacles can take more wire.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
pa_stats [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L385) · [`Pa_CommandStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L153)

Symbols in the handler · [`Pa_ManHasPlacement`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L163) · [`Pa_PrintMetrics`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L168)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [Glossary](../glossary.md)
