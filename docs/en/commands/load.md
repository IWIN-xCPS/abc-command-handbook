# `load`

[简体中文](../../zh/commands/load.md)

Retrieve the best mapped network selected by `save`. Its slot is separate from the ordinary `backup` copy.

![Best candidate from save → Retrieve mapped network → Current mapped design](../figures/load.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`save`](save.md)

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

The reloaded design has 13 nodes, area 20.00 and delay 4.90, matching the candidate recorded at save time.

An ABC session tracks a current network and can retain numbered backups across network edits. Settings control retention.

## Options

```text
load [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Save milestones to disk. Restoring a network backup will not undo file writes or restore the separate GIA workspace.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L81) · [`Abc_CommandAbcLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L432)

Symbols in the handler · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L453)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [`save`](save.md) · [Glossary](../glossary.md)
