# `pa_rf`

[简体中文](../../zh/commands/pa_rf.md)

Refactor local logic using existing placement, with limits of ten inputs per node and sixteen per cone.

![Placed logic cone → Refactor using positions → New local decomposition](../figures/pa_rf.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`pa_place`](pa_place.md)

## Quick start

```abc
read examples/pilot.blif
strash
pa_place
pa_rf -v
pa_stats
```

Example output

```text
pa_rf: nodes = 20  HPWL = 22.796  overflow = 0.4505
pa_stats: nodes = 20  HPWL = 22.796  overflow = 0.4505
```

## How it works

Refactoring keeps 20 nodes and cuts HPWL from 46.248 to 22.796. Overflow rises from 0.0990 to 0.4505, indicating higher local density pressure despite the shorter estimated wiring.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
pa_rf [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | Help entry · toggle snapping new nodes to the mapped-cell clusters inherited by pa_strash | no |
| `-v` | Help entry · toggle verbose printout | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L388) · [`Pa_CommandRefactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L304)

Symbols in the handler · [`Pa_RunOperator`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L306)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [Glossary](../glossary.md)
