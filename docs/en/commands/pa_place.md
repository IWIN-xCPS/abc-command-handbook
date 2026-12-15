# `pa_place`

[简体中文](../../zh/commands/pa_place.md)

Place a hashed AIG or cell network to initialize placement-aware rewriting, refactoring and resubstitution.

![AIG or cell network → Place nodes → Positions for pa_rw](../figures/pa_place.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
pa_place -v
pa_stats
```

Example output

```text
pa_place: nodes = 20  HPWL = 46.248  overflow = 0.0990
pa_stats: nodes = 20  HPWL = 46.248  overflow = 0.0990
```

## How it works

The 20-node example starts at HPWL 46.248 and overflow 0.0990. For separate rewriting and refactoring trials, place the same original graph afresh each time.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
pa_place [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L384) · [`Pa_CommandPlace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L97)

Symbols in the handler · [`Pa_ManClearPlacement`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L124) · [`Pa_ManPlace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L126) · [`Pa_PrintMetrics`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L128)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
