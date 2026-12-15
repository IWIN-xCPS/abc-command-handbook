# `emap`

[简体中文](../../zh/commands/emap.md)

Structurally map a hashed AIG with GENLIB, considering suitable multi-output gates when available.

![Find AIG structures → Match library gates → EMAP result on pilot · Compared with amap, one more cell saves one area unit. Both results have delay 4.90 even though emap has one more level.](../figures/emap.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
emap
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    15  edge =     30  area =21.00  delay = 4.90  lev = 6
```

## How it works

The `-v` field `MOG pairs` counts multi-output pairs found in the library. When it is zero, toggling `-m` cannot add matching candidates.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
emap [-amvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle area-oriented mode without required-time pruning | no |
| `-m` | toggle using multi-output gates when present | yes |
| `-v` | toggle verbose output | no |
| `-h` | prints the command summary | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L40) · [`Emap_Command`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L74)

Symbols in the handler · [`Emap_CommandCountMogPairs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L122) · [`Mio_LibraryReadName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L126) · [`Mio_LibraryReadGateNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L126) · [`Emap_ManMapAigStructural`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L129)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
