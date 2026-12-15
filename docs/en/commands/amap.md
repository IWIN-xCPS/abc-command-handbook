# `amap`

[简体中文](../../zh/commands/amap.md)

Select cells with AMAP, favoring area by default. Adjust the area-delay tradeoff and control XOR and mux matching independently.

![Enumerate candidate cuts → Compare matching cells → AMAP result on pilot · Area adds the costs of chosen cells. The 14-cell result costs 22.00, while emap uses 15 cells for 21.00 on the same library.](../figures/amap.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
amap
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     30  area =22.00  delay = 4.90  lev = 5
```

## How it works

On the teaching library, `amap` uses 14 nodes with area 22.00 and `emap` uses 15 with area 21.00. Different cell weights explain why saving a gate can cost more area.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
amap [-FAC <num>] [-EQ <float>] [-mxisvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of iterations of area flow | 1 |
| `-A num` | the number of iterations of exact area | 4 |
| `-C num` | the maximum number of cuts at a node | 500 |
| `-E float` | sets epsilon used for tie-breaking | 0.001000 |
| `-Q float` | area/delay preference ratio | 0.00 (area-only) |
| `-m` | toggles using MUX matching | no |
| `-x` | toggles using XOR matching | yes |
| `-i` | toggles assuming inverters are free | no |
| `-s` | toggles sweep after mapping | no |
| `-v` | toggles verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L80) · [`Abc_CommandAmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L981)

Symbols in the handler · [`Abc_NtkDarAmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L987) · [`Abc_NtkFraigSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L988) · [`Amap_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L993) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1084) · [`Abc_NtkBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1090)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
