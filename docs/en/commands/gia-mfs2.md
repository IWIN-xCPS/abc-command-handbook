# `&mfs2`

[简体中文](../../zh/commands/gia-mfs2.md)

Optimize and remap LUTs with SAT, aiming by default to reduce count without increasing LUT depth. Unmapped inputs get an initial cover first.

![Initial LUT mapping → Optimize and remap by SAT → Save LUTs within depth bound · The sample still has seven LUTs at depth three. A search for a smaller cover need not succeed.](../figures/gia-mfs2.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&mfs2 -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## How it works

The `-d` pass reduces depth first and uses that depth as a bound for area recovery. The `-a` mode permits extra levels to save area, so the two switches are mutually exclusive.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&mfs2 [-KSNPRWFMCB <num>] [-amcdepAqvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the target LUT size (2 <= num <= 6) | 6 |
| `-S <num>` | the LUT structure size for delay search (1 <= num <= 3) | 3 |
| `-N <num>` | the cut size for delay search (K <= num <= 10) | 10 |
| `-P <num>` | the number of cuts for delay search (2 <= num <= 500) | 128 |
| `-R <num>` | max complete delay-mode iterations (1 <= num) | 1 |
| `-W <num>` | the number of levels in the TFO cone (0 <= num) | 2 |
| `-F <num>` | the max number of fanouts to skip (1 <= num) | 30 |
| `-M <num>` | the max node count of windows to consider (0 = no limit) | 300 |
| `-C <num>` | the max number of conflicts in one SAT run (0 = no limit) | 5000 |
| `-B <num>` | choice SAT conflicts (0 = no limit; also capped by -C) | 100 |
| `-a` | minimize area without a depth constraint (incompatible with -d) | — |
| `-m` | toggle returning a LUT mapping | yes |
| `-c` | toggle using several cuts in delay search | no |
| `-d` | reduce depth, then minimize area under the achieved depth bound | — |
| `-e` | toggle extra divisor search in delay mode (formerly -d) | no |
| `-p` | restrict delay search to critical paths of the LUT mapping (default) | — |
| `-A` | search all nodes in delay mode | — |
| `-q` | add structural choices and a final SAT/IF area pass (included in -d) | — |
| `-v` | toggle printing optimization summary | no |
| `-w` | toggle printing detailed stats for each node | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L81) · [`Abc_CommandAbc9Mfsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1563)

Symbols in the handler · [`Sbd_NtkPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1565) · [`Sbd_ParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1568) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1742)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
