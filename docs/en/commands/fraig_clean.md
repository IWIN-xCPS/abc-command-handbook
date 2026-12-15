# `fraig_clean`

[简体中文](../../zh/commands/fraig_clean.md)

Clear the internal snapshots reserved for FRAIG merging. Use this after the stored candidates are no longer needed.

![Stored AIG copies → Clear the FRAIG store → Current network survives · The stored copies are independent of the current network. Clearing the store cannot undo a change to the live network.](../figures/fraig_clean.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`fraig_store`](fraig_store.md)

## Quick start

```abc
read examples/pilot.blif
strash
fraig_store
fraig_clean
```

## How it works

`fraig_store` saves separate copies. Clearing them leaves the current network available for `print_stats`, but any later merge needs fresh snapshots.

An ABC session tracks a current network and can retain numbered backups across network edits. Settings control retention.

## Options

```text
fraig_clean [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | Source · Toggle duplication via `fDuplicate` | — |
| `-h` | print the command usage | — |

## Pitfalls

Save milestones to disk. Restoring a network backup will not undo file writes or restore the separate GIA workspace.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L109) · [`Abc_CommandFraigClean`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1211)

Symbols in the handler · [`Abc_NtkFraigStoreClean`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1232)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read`](read.md) · [`strash`](strash.md) · [`fraig_store`](fraig_store.md) · [Glossary](../glossary.md)
