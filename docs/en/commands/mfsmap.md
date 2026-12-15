# `mfsmap`

[简体中文](../../zh/commands/mfsmap.md)

Exploit don’t-cares in a cell-mapped network. The default reduces area under the initial GENLIB block-delay bound.

![Cell-mapped network → Exploit don't-cares → Trade area under delay cap](../figures/mfsmap.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
mfsmap
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## How it works

The example’s `area = 20.00` and `delay = 4.90` depend on the cell library. Functionally identical cells can differ in area and delay, so `nd = 13` alone cannot measure improvement.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
mfsmap [-a|-d] [-RIOVFKLHSMCNPWDE <num>] [-trmzespTlvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-R <num>` | max complete optimization iterations (1 <= num) | 1 |
| `-I <num>` | TFI cone levels (1 <= num) | 100 |
| `-O <num>` | the number of levels in the TFO cone (0 <= num) | 100 |
| `-V <num>` | the number of levels in the TFI/TFO cone (1 <= num) | 100 |
| `-F <num>` | the max number of fanouts to skip (1 <= num) | 10 |
| `-K <num>` | the max number of variables (2 <= num <= 8 ) | 6 |
| `-L <num>` | the min size of max fanout-free cone (MFFC) (area-only) | 1 |
| `-H <num>` | the max size of max fanout-free cone (MFFC) (area-only) | 3 |
| `-S <num>` | max decomposition attempts per node (1 <= num <= 4) | 1 |
| `-M <num>` | the max node count of windows to consider (0 = no limit) | 0 |
| `-C <num>` | the max number of conflicts in one SAT run (0 = no limit) | 0 |
| `-N <num>` | max nodes to try per iteration (0 = all) | 0 |
| `-P <num>` | one particular node to try (0 = none) | 0 |
| `-W <num>` | size of timing window in percents (0 <= num <= 100) | 1 |
| `-D <num>` | size of critical-timing delay-delta (in picoseconds) | 0 |
| `-E <num>` | delay-area tradeoff (in picoseconds per area-unit) | 0 |
| `-T` | toggle printing delay profile statistics | no |
| `-a` | minimize area without a delay constraint | — |
| `-r` | toggle using reverse topo order for area minimization | no |
| `-m` | toggle detecting multi-input AND/OR gates | no |
| `-z` | toggle zero-cost replacements | no |
| `-e` | toggle using more effort | no |
| `-s` | toggle using simulation | no |
| `-p` | toggle printing decompositions | no |
| `-d` | minimize delay; allow area growth only if delay decreases (except with -P) | — |
| `-t` | preserve initial GENLIB delay in area mode (default; overrides -a) | — |
| `-l` | toggle printing library usage statistics | no |
| `-v` | toggle printing optimization summary | no |
| `-w` | toggle printing detailed stats for each node | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L75) · [`Abc_CommandMfs3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L113)

Symbols in the handler · [`Abc_NtkPerformMfs3Rounds`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L115) · [`Sfm_ParSetDefault3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L116) · [`Abc_CommandAmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L379) · [`Abc_CommandMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L379) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L383)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
