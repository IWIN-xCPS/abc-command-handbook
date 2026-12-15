# `fraig_store`

[简体中文](../../zh/commands/fraig_store.md)

Save an implementation for later merging. Store before and after optimization so `fraig_restore` can use both structures.

![Current implementation → Check interface → Snapshot for fraig_restore · ABC compares later snapshots with the first interface. A saved copy keeps its structure while subsequent passes change the current graph.](../figures/fraig_store.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `fsto`

## Quick start

```abc
read examples/pilot.blif
strash
fraig_store
balance
fraig_store
fraig_restore
print_stats
```

Example output

```text
Fraiging part    1  (out of    1)  PI =    10. PO =     3. And =     31. Lev =    4.                                                                                          pilot      …
```

## How it works

Each new snapshot is checked against the first interface. If even name matching fails, the command discards earlier snapshots and keeps the new network alone, so avoid interleaving designs.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
fraig_store [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | Source · Toggle duplication via `fDuplicate` | — |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L107) · [`Abc_CommandFraigStore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1062)

Symbols in the handler · [`Abc_NtkFraigStore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1092)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
