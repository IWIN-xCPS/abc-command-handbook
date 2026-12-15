# `pa_rs`

[简体中文](../../zh/commands/pa_rs.md)

Use placement in resubstitution over eight-input cuts, reusing existing signals with up to two new nodes per replacement.

![8-input cut → Reuse nearby signals → At most two new nodes](../figures/pa_rs.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`pa_place`](pa_place.md)

## Quick start

```abc
read examples/pilot.blif
strash
pa_place
pa_rs -v
pa_stats
```

Example output

```text
pa_rs: nodes = 19  HPWL = 39.042  overflow = 0.1454
pa_stats: nodes = 19  HPWL = 39.042  overflow = 0.1454
```

## How it works

Resubstitution reduces the example from 20 to 19 nodes and HPWL from 46.248 to 39.042. Reusing a node can add fanouts elsewhere, so inspect overflow as well.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
pa_rs [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | Help entry · toggle snapping new nodes to the mapped-cell clusters inherited by pa_strash | no |
| `-v` | Help entry · toggle verbose printout | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L386) · [`Pa_CommandResubstitute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L272)

Symbols in the handler · [`Pa_RunOperator`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L274)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [Glossary](../glossary.md)
