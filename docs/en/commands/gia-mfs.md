# `&mfs`

[简体中文](../../zh/commands/gia-mfs.md)

Use local don’t-cares to remove LUT inputs or replace dependencies in an existing cover. Check for LUT mapping with `&ps` first.

![Four LUT inputs → Compare x = 0 and x = 1 → Remove the redundant pin · If both cofactors agree wherever the output matters, changing x cannot affect the result. The LUT stays, but it needs one fewer wire.](../figures/gia-mfs.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&mfs
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## How it works

An input may be removable if changing it leaves observable values at the window boundary unchanged. Comparing `edge` can reveal this saving even when `lut` stays constant.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&mfs [-WFDMLCN <num>] [-daeblvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W <num>` | the number of levels in the TFO cone (0 <= num) | 5 |
| `-F <num>` | the max number of fanouts to skip (1 <= num) | 30 |
| `-D <num>` | the max depth nodes to try (0 = no limit) | 100 |
| `-M <num>` | the max node count of windows to consider (0 = no limit) | 2000 |
| `-L <num>` | the max increase in node level after resynthesis (0 <= num) | 0 |
| `-C <num>` | the max number of conflicts in one SAT run (0 = no limit) | 5000 |
| `-N <num>` | the max number of nodes to try (0 = all) | 0 |
| `-d` | toggle performing redundancy removal | no |
| `-a` | toggle minimizing area or area+edges | area+edges |
| `-e` | toggle high-effort resubstitution | no |
| `-b` | toggle preserving all white boxes | no |
| `-l` | toggle deriving don't-cares | no |
| `-v` | toggle printing optimization summary | no |
| `-w` | toggle printing detailed stats for each node | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L79) · [`Abc_CommandAbc9Mfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1388)

Symbols in the handler · [`Sfm_ParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1392) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1510) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1515) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1520) · [`Abc_MfsOptimize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1525)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
