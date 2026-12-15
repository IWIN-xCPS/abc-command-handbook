# `mfs`

[简体中文](../../zh/commands/mfs.md)

Simplify nodes using assignments hidden by downstream logic in a local window. Window size and conflict limits control effort.

![A node x feeds y = x·en → en = 0 hides x → en = 1 exposes x · If this is the only path from x to an output, changing x when en = 0 cannot change the observable result. This extra freedom can simplify x.](../figures/mfs.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
mfs
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    22  lev = 3
```

## How it works

If the sole user of `x` computes `x ∧ en`, the value of `x` has no effect when `en = 0`. This freedom can simplify the implementation of `x`.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
mfs [-WFDMLC <num>] [-draestpgcvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W <num>` | the number of levels in the TFO cone (0 <= num) | 2 |
| `-F <num>` | the max number of fanouts to skip (1 <= num) | 30 |
| `-D <num>` | the max depth nodes to try (0 = no limit) | 20 |
| `-M <num>` | the max node count of windows to consider (0 = no limit) | 300 |
| `-L <num>` | the max increase in node level after resynthesis (0 <= num) | 0 |
| `-C <num>` | the max number of conflicts in one SAT run (0 = no limit) | 5000 |
| `-d` | toggle performing redundancy removal | no |
| `-r` | toggle resubstitution and dc-minimization | resub |
| `-a` | toggle minimizing area or area+edges | area+edges |
| `-e` | toggle high-effort resubstitution | no |
| `-s` | toggle evaluation of edge swapping | no |
| `-t` | toggle using artificial one-hotness conditions | no |
| `-p` | toggle power-aware optimization | no |
| `-g` | toggle using new SAT solver | no |
| `-c` | toggle printing careset at each node | no |
| `-v` | toggle printing optimization summary | no |
| `-w` | toggle printing detailed stats for each node | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L71) · [`Abc_CommandMfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L229)

Symbols in the handler · [`Abc_NtkMfsParsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L235) · [`Abc_NtkMfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L359)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`if`](if.md) · [Glossary](../glossary.md)
