# `mfs2`

[简体中文](../../zh/commands/mfs2.md)

Search for replacements using don’t-cares in a logic network. Tune local windows or use information from induction checks.

![Limit window by -W and -M → Find don't-cares → Search for a replacement](../figures/mfs2.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
mfs2
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  cube =    13  lev = 3
```

## How it works

`-W` bounds levels toward fanouts and `-M` caps nodes in the whole window. A shallow window with many branches can still reach the node limit.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
mfs2 [-WFDMLCZNI <num>] [-daeijlvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W <num>` | the number of levels in the TFO cone (0 <= num) | 2 |
| `-F <num>` | the max number of fanouts to skip (1 <= num) | 30 |
| `-D <num>` | the max depth nodes to try (0 = no limit) | 20 |
| `-M <num>` | the max node count of windows to consider (0 = no limit) | 300 |
| `-L <num>` | the max increase in node level after resynthesis (0 <= num) | 0 |
| `-C <num>` | the max number of conflicts in one SAT run (0 = no limit) | 5000 |
| `-Z <num>` | treat the first &lt;num> logic nodes as fixed (0 = none) | 0 |
| `-N <num>` | the max number of nodes to try (0 = all) | 0 |
| `-I num` | the number of additional frames inserted | 0 |
| `-d` | toggle performing redundancy removal | no |
| `-a` | toggle minimizing area or area+edges | area+edges |
| `-e` | toggle high-effort resubstitution | no |
| `-i` | toggle using inductive don't-cares | no |
| `-j` | toggle using all flops when "-i" is enabled | no |
| `-l` | toggle deriving don't-cares | no |
| `-v` | toggle printing optimization summary | no |
| `-w` | toggle printing detailed stats for each node | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L72) · [`Abc_CommandMfs2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L401)

Symbols in the handler · [`Abc_NtkPerformMfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L403) · [`Abc_NtkMfsAfterICheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L404) · [`Sfm_ParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L409)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`if`](if.md) · [Glossary](../glossary.md)
