# `empty`

[简体中文](../../zh/commands/empty.md)

Remove stored networks from this session. Save designs you need before starting an independent experiment.

![Stored networks → Clear session networks → No current design](../figures/empty.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
empty
```

## How it works

Commands requiring a network need another load after the reset. The input file on disk remains available.

An ABC session tracks a current network and can retain numbered backups across network edits. Settings control retention.

## Options

```text
empty [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Save milestones to disk. Restoring a network backup will not undo file writes or restore the separate GIA workspace.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L110) · [`CmdCommandEmpty`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1197)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read`](read.md) · [Glossary](../glossary.md)
