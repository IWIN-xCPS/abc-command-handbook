# `&eslim`

[简体中文](../../zh/commands/gia-eslim.md)

Improve local circuits with SAT-based exact synthesis. Mode 1 bounds both exported AIG size and depth.

![Local subcircuit → Encode exact synthesis → Seek a smaller AIG with SAT](../figures/gia-eslim.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&eslim -D 1 -I 2
```

Example output

```text
Set seed: 191382705
Apply eSLIM (timeout: 1800) 1 times.
Apply inprocessing
…
Delay reduction eSLIM: 0
Delay reduction inprocessing: 3
```

## How it works

The first `-C` value bounds levels toward outputs and the optional second bounds levels toward inputs. Smaller bounds expose less context when constructing the local Boolean relation.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
&eslim [-CDIPRSTVWXZ <num>] [-cfhistx]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C <num> [<num>]` | approximate Boolean relations by only considering the first C levels in the cone | — |
| `-D <num>` | delay mode: 0 = area, 1 = area with depth bound, 2 = area then depth, 3 = depth | 0 |
| `-I <num>` | the maximal number of iterations (0 = no limit) for the individual eSLIM runs | 0 |
| `-P <num>` | the probability of expanding a node | 0.50 |
| `-R <num>` | the number of runs of eSLIM + Inprocessing | 1 |
| `-S <num>` | the maximal size of considered subcircuits | 6 |
| `-T <num>` | the timeout in seconds for the individual eSLIM runs | 1800 |
| `-V <num>` | the verbosity level | 1 |
| `-W <m> <n>` | Use m windows of size n | 0, 500 |
| `-X <num>` | the maximal number of additional gates that may be used for depth optimisation | 0 |
| `-Z <num>` | use a fixed seed | — |
| `-c` | toggle bias for selection of nodes on the critical path | no |
| `-f` | toggle forward expansion of root nodes | no |
| `-h` | print the command usage | — |
| `-i` | toggle inprocessing | yes |
| `-s` | toggle filling subcircuits | no |
| `-t` | toggle using the taboo list | no |
| `-x` | allow xor-gates | no |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L82) · [`Abc_CommandAbc9eSLIM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1807)

Symbols in the handler · [`Abc_CommandAbc9Test`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1985)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
