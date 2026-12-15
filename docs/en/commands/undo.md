# `undo`

[简体中文](../../zh/commands/undo.md)

Restore the previously saved network. Check its statistics after the rollback. Files already written remain on disk.

![Current design → Roll back one saved step → Written files stay on disk](../figures/undo.svg)

## When to use

Before running the example · [`set`](set.md) → [`read`](read.md) → [`strash`](strash.md) → [`balance`](balance.md)

Aliases and shortcuts · `u`

## Quick start

```abc
set backup
read examples/pilot.blif
strash
balance
undo
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

Rollback follows saved network versions. Printing a statistic typically creates no new version.

An ABC session tracks a current network and can retain numbered backups across network edits. Settings control retention.

## Options

```text
undo
```

No short options are listed.

## Pitfalls

Save milestones to disk. Restoring a network backup will not undo file writes or restore the separate GIA workspace.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L108) · [`CmdCommandUndo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1047)

[`print_stats`](print_stats.md) · [`recall`](recall.md) · [`set`](set.md) · [`read`](read.md) · [`strash`](strash.md) · [`balance`](balance.md) · [Glossary](../glossary.md)
