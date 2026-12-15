# `backup`

[简体中文](../../zh/commands/backup.md)

Copy the network to a dedicated backup slot for later `restore`. A new backup overwrites that slot.

![Save the original pilot → Balance the working copy → Restore the saved graph · The AND count is 20 before and after balancing. The depth returning from 4 to 7 reveals that restore recovered the earlier structure.](../figures/backup.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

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

Restoring after balancing brings `lev` back to 7. The AND count alone hides the change because it is 20 both before and after balancing.

An ABC session tracks a current network and can retain numbered backups across network edits. Settings control retention.

## Options

```text
backup [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Save milestones to disk. Restoring a network backup will not undo file writes or restore the separate GIA workspace.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L78) · [`Abc_CommandBackup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L246)

Symbols in the handler · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L270)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
