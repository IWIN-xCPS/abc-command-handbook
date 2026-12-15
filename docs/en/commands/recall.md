# `recall`

[简体中文](../../zh/commands/recall.md)

Recall a network by its saved step number. Replay the input flow if that step has fallen out of the backup history.

![Saved step number → Look up network history → Restore matching snapshot](../figures/recall.svg)

## When to use

Before running the example · [`set`](set.md) → [`set`](set.md) → [`read`](read.md) → [`strash`](strash.md) → [`balance`](balance.md)

## Quick start

```abc
set backup
set savesteps 4
read examples/pilot.blif
strash
balance
recall 3
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

The handler searches the backup chain by step and duplicates the matching network. The restored graph here has 20 ANDs.

An ABC session tracks a current network and can retain numbered backups across network edits. Settings control retention.

## Options

```text
recall -h <num>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Save milestones to disk. Restoring a network backup will not undo file writes or restore the separate GIA workspace.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L109) · [`CmdCommandRecall`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1081)

Symbols in the handler · [`Cmd_FlagReadByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1108) · [`Abc_NtkBackup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1120) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1124) · [`Abc_NtkStep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1155)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`set`](set.md) · [`read`](read.md) · [`strash`](strash.md) · [`balance`](balance.md) · [Glossary](../glossary.md)
