# `agr`

[简体中文](../../zh/commands/agr.md)

Restructure a combinational AIG adaptively using placement geometry. Vary the initial movement step and compare estimated wirelength.

![Placed combinational AIG → Move and restructure → Estimate wirelength](../figures/agr.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
agr -v
print_stats
```

Example output

```text
agr: broad RS  roots = 20  nodes 20 -> 20
agr: broad RW  roots = 20  nodes 20 -> 20
agr: broad RF  roots = 20  nodes 20 -> 20
…
agr: nodes 20 -> 19  HPWL 46.248 -> 47.711  time 0.13 sec
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  4
```

## How it works

Read the final line for the whole run. The example saves one node but raises HPWL from 46.248 to 47.711, so local compaction gains did not offset the other changes.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
agr [-S <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S <num>` | initial placement step in bin widths | 0.28 |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L215) · [`Agr_Command`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L123)

Symbols in the handler · [`Agr_PrintUsage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L138) · [`Agr_ParsePositive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L140) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L160) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L170) · [`Agr_SetVerbose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L171)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
