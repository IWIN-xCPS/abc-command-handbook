# `elslim`

[简体中文](../../zh/commands/elslim.md)

Replace small regions of a LUT network with SAT-based exact synthesis. Set the permitted gate fanin before comparing area.

![Small LUT window → Exact SAT synthesis → Compare replacement area](../figures/elslim.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
elslim -G 4 -D 0 -I 2
```

Example output

```text
Set seed: 197729166
Apply eSLIM (timeout: 1800) 1 times.
Apply inprocessing
…
Delay reduction eSLIM: 0
Delay reduction inprocessing: 0
```

## How it works

`-G 4` permits up to four inputs per new gate and `-S` bounds the gates considered together. With area-only `-D 0`, check whether depth increases.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
elslim [-CDGIPRSTVWXZ <num>] [-cfhist]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C <m> [n]` | bound relation fanout to m levels, optionally fanin to n | unbounded |
| `-D <num>` | delay mode: 0 = area, 1 = area with depth bound, 2 = area then depth, 3 = depth | 0 |
| `-G <num>` | the maximal number of fanins gates may use (at most 6) | 2 |
| `-I <num>` | the maximal number of iterations (0 = no limit) for the individual eSLIM runs | 0 |
| `-P <num>` | the probability of expanding a node | 0.50 |
| `-R <num>` | the number of runs of eSLIM + Inprocessing | 1 |
| `-S <num>` | the maximal size of considered subcircuits | 4 |
| `-T <num>` | the timeout in seconds for the individual eSLIM runs | 1800 |
| `-V <num>` | the verbosity level | 1 |
| `-W <m> <n>` | use m windows of n nodes, only in mode 0 | 0, 500 |
| `-X <num>` | the maximal number of additional gates that may be used for depth optimization | 0 |
| `-Z <num>` | use a fixed seed | random |
| `-c` | toggle bias for selection of nodes on the critical path | no |
| `-f` | toggle forward expansion of root nodes | no |
| `-h` | print the command usage | — |
| `-i` | toggle LUT inprocessing in mode 0 | yes |
| `-s` | toggle filling subcircuits | no |
| `-t` | toggle using the taboo list | no |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L84) · [`Abc_CommandAbc9elSLIM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2661)

Symbols in the handler · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2859)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`if`](if.md) · [Glossary](../glossary.md)
