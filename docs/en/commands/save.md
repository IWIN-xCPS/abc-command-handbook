# `save`

[简体中文](../../zh/commands/save.md)

Compare the mapped design with the saved candidate and update the slot on improvement. Use `-a` to prioritize area.

![Current mapped design → Compare with saved best → Replace only if better](../figures/save.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
save
load
print_stats
```

Example output

```text
Updating the best network (Area =      20.00  Delay =       4.90  Nodes =     13  Level =      4).
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## How it works

The message `Updating the best network` confirms that the candidate entered the saved slot. This run records area 20.00 and delay 4.90.

An ABC session tracks a current network and can retain numbered backups across network edits. Settings control retention.

## Options

```text
save [-ah]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle using area as the primary metric | no |
| `-h` | print the command usage | — |

## Pitfalls

Save milestones to disk. Restoring a network backup will not undo file writes or restore the separate GIA workspace.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L80) · [`Abc_CommandAbcSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L377)

Symbols in the handler · [`Abc_NtkCompareWithBest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L404) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L410)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [Glossary](../glossary.md)
