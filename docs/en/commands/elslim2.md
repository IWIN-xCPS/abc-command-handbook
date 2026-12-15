# `elslim2`

[简体中文](../../zh/commands/elslim2.md)

Intensify local LUT synthesis under a depth bound. Set two to six fanins and tune iterations per window.

![Depth bound + LUT window → Retry local synthesis → Keep depth within bound](../figures/elslim2.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
elslim2 -G 4 -I 2
```

Example output

```text
elslim2: budget 1800 s, K=4, seed 1
elslim2 K=4: nodes 7 -> 7, levels 3 -> 2, 0.124 s, 2 iterations; iteration limit.
Interrupted synthesis queries: 1; relation attempts: 0
```

## How it works

Omitting `-G` retains the input network’s LUT width. `-I 2` allows at most two iterations per run or window and uses conflict budgets for individual queries.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
elslim2 [-BCDEGIJLNPQRSTUVWXZz <num>] [-cfhijrstv]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-B <num>` | base synthesis budget per size in milliseconds (0 = legacy) | 5 |
| `-C <m> [n]` | bound relation fanout/fanin levels when local contexts are disabled with -r | — |
| `-D <num>` | mode: 0 = area, 1 = area with depth bound, 2 = area then depth, 3 = depth | 1 |
| `-E <num>` | extra existing divisors per cut (0 to 8) | 3 |
| `-G <num>` | maximum LUT fanins, including the input network (2 to 6) | input width |
| `-I <num>` | maximum iterations per run (0 = no limit) | 0 |
| `-J <num>` | native LUT restructuring: 0 = off, 1 = once, 2 = adaptive, 3 to 6 = periodic | 5 |
| `-L <num>` | protect depth gains down to this percent of input levels (0 = off) | 80 |
| `-N <num>` | random seed | 1 |
| `-P <num>` | probability of expanding a node | 0.50 |
| `-Q <num>` | synthesis SAT settings, 0 to 5 = CaDiCaL, 6 = Glucose3 | 6 |
| `-R <num>` | number of runs sharing the overall budget | 1 |
| `-S <num>` | maximum cut size in LUTs | 4 |
| `-T <num>` | overall elapsed-time budget in seconds (fractional allowed) | 1800 |
| `-U <num>` | relation budget per context in seconds | 1 |
| `-V <num>` | verbosity, 0 to 3 | 1 |
| `-W <m> <n>` | select up to m windows of n nodes in modes 0/1 | — |
| `-X <num>` | additional LUTs allowed for depth optimization | 0 |
| `-Z <num>` | maximum worker cores | 1 |
| `-c` | toggle critical-path selection bias | no |
| `-f` | toggle forward expansion | yes |
| `-h` | print the command usage | — |
| `-i` | toggle native inprocessing in modes 0/1 | yes |
| `-j` | toggle depth refinement after area search in mode 1 | no |
| `-r` | toggle bounded local relations | yes |
| `-s` | toggle filling rejected cut candidates | no |
| `-t` | toggle the taboo list | yes |
| `-v` | toggle exhaustive relations with SAT fallback | yes |
| `-z <num>` | maximum cut inputs, including divisors (at least -G, at most 16) | 10 |
| `-0` | toggle heuristic early stopping | yes |
| `-1 <num>` | evaluated cuts per root before retry/escalation | 100 |
| `-/` | Show the extended help | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L85) · [`Abc_CommandAbc9elSLIM2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2975)

Symbols in the handler · [`Es2_SetLutParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2980) · [`Es_ReadUnsigned`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2988) · [`Es2_ReadNonnegativeInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2991) · [`Abc_MaxInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L3110) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L3110)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`if`](if.md) · [Glossary](../glossary.md)
