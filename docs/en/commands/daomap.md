# `daomap`

[简体中文](../../zh/commands/daomap.md)

Run three DAOmap passes on a flat SOP network to produce LUTs of a chosen width. A flat BLIF file can also supply the input.

![Flat SOP → Three DAOmap passes → K-input LUT network](../figures/daomap.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
daomap -K 4
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     22  cube =    12  lev = 3
```

## How it works

For the four-input example, `nd = 7` counts mapped nodes and `cube = 12` counts product terms in their sum-of-products descriptions. Compare LUT counts using the former or the per-pass `-v` report.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
daomap [-K <num>] [-vh] [file.blif]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | LUT size, from 2 to 6 | 5 |
| `-v` | toggle printing the LUT count and depth of each pass | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L106) · [`Abc_CommandDaomap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDaomap.c#L756)

Symbols in the handler · [`Io_ReadNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDaomap.c#L786) · [`Dao_Map`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDaomap.c#L798)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
