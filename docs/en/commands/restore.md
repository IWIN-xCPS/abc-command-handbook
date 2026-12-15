# `restore`

[简体中文](../../zh/commands/restore.md)

Recover a network copy from the `backup` slot to compare alternative passes from the same starting design.

![Saved backup slot → Retrieve saved copy → Restored current network](../figures/restore.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`backup`](backup.md) → [`balance`](balance.md)

## Quick start

```abc
read examples/pilot.blif
strash
backup
balance
restore
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

Restoration duplicates the backup into the current network, letting multiple experiments start from the same stored copy.

An ABC session tracks a current network and can retain numbered backups across network edits. Settings control retention.

## Options

```text
restore [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Save milestones to disk. Restoring a network backup will not undo file writes or restore the separate GIA workspace.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L79) · [`Abc_CommandRestore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L291)

Symbols in the handler · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L312)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read`](read.md) · [`strash`](strash.md) · [`backup`](backup.md) · [`balance`](balance.md) · [Glossary](../glossary.md)
