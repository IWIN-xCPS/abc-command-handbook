# `fraig_restore`

[简体中文](../../zh/commands/fraig_restore.md)

Combine stored AIG snapshots and use functional equivalence to recover alternative structures as choices in the current network.

![AIG snapshots → Merge equivalent signals → AIG with choices · Snapshots before and after balancing can implement the same function with different trees. The merged graph retains such choices for mapping.](../figures/fraig_restore.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`fraig_store`](fraig_store.md) → [`balance`](balance.md) → [`fraig_store`](fraig_store.md)

Aliases and shortcuts · `fres`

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

The example stores snapshots before and after balancing. Merging reports `choice = 4` because alternatives can occur at several sites within the same pair of graphs.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
fraig_restore [-RDC num] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-R num` | number of random patterns (127 < num < 32769) | design-dependent |
| `-D num` | number of systematic patterns (127 < num < 32769) | design-dependent |
| `-C num` | number of backtracks for one SAT problem | 1000 |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L108) · [`Abc_CommandFraigRestore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1118)

Symbols in the handler · [`Abc_NtkFraigRestore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1180)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`fraig_store`](fraig_store.md) · [`balance`](balance.md) · [Glossary](../glossary.md)
