# `pa_rw`

[简体中文](../../zh/commands/pa_rw.md)

Evaluate equivalent rewrites of four-input cuts on a placed AIG and use geometry when selecting local implementations.

![Four-input cut → Score using placement → Compare pilot HPWL · Both pa_rw and pa_rf leave 20 nodes. A different arrangement changes the bounding boxes of their nets.](../figures/pa_rw.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`pa_place`](pa_place.md)

## Quick start

```abc
read examples/pilot.blif
strash
pa_place
pa_rw -v
pa_stats
```

Example output

```text
pa_rw: nodes = 20  HPWL = 22.076  overflow = 0.4194
pa_stats: nodes = 20  HPWL = 22.076  overflow = 0.4194
```

## How it works

Both rewriting and `pa_rf` retain 20 nodes here. Rewriting gives HPWL 22.076 against 22.796 for refactoring, showing that equal node counts can yield different wire estimates.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
pa_rw [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | Help entry · toggle snapping new nodes to the mapped-cell clusters inherited by pa_strash | no |
| `-v` | Help entry · toggle verbose printout | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L387) · [`Pa_CommandRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L288)

Symbols in the handler · [`Pa_RunOperator`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L290)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [Glossary](../glossary.md)
