# `dchoice`

[简体中文](../../zh/commands/dchoice.md)

Compute structural choices by partitioned solving. Limit levels and SAT conflicts before using a choice-aware mapper.

![Partitioned AIG → Check equivalence by SAT → Choices for mapping · Equivalent structures can expose different cuts. Retaining both lets a later mapping pass decide which one to use.](../figures/dchoice.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
dchoice
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     39 (choice = 6)  lev =  4
```

## How it works

The reported `and = 39 (choice = 6)` includes interchangeable logic. Mapping can select different implementations at different sites and need not use all 39 ANDs.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
dchoice [-C num] [-L num] [-blcvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the max number of conflicts at a node | 1000 |
| `-L num` | the max level of nodes to consider (0 = not used) | 0 |
| `-b` | toggle internal balancing | yes |
| `-l` | toggle updating level | yes |
| `-c` | toggle constructive computation of choices | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L100) · [`Abc_CommandDChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L267)

Symbols in the handler · [`Abc_NtkDChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L273)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
