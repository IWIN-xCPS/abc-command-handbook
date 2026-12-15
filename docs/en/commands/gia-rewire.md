# `&rewire`

[简体中文](../../zh/commands/gia-rewire.md)

Optimize an AIG by iteratively reconnecting logic and extracting shared terms. Bound both iterations and time on a first trial.

![AIG connections → Rewire local logic → Extract shared terms](../figures/gia-rewire.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&rewire -I 2 -T 2
&ps
```

Example output

```text
Initial target    :    20 (AND2 =    20 Level =   7)
Iteration       1(1) :    20 (AND2 =    20 Level =   7) -> Iteration       2(1) :    20 (AND2 =    20 Level =   7) -> Total solving time =       0.00 sec
Cumulatively reduced area by 0.00 % (20 -> 20) after 2 iterations.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

The example’s `20 -> 20` counts ANDs, hence the reported area saving of 0%. Load the target library before switching `-M` to evaluate rewiring by its mapped result.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&rewire [-IEGDFLRMASTV <num>] [-csh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of iterations | 100000 |
| `-E <num>` | the number of fanins to add to all nodes | 128 |
| `-G <num>` | the number of fanins to add to one node | 4 |
| `-D <num>` | the number of shared divisors to extract (-1: unlimited) | -1 |
| `-F <num>` | the limit on the fanin count at a node | 8 |
| `-S <num>` | the random seed (0: random, >= 1: user defined) | 1 |
| `-T <num>` | the timeout in seconds (0: unlimited) | 0 |
| `-M <num>` | optimization target | aig |
| `-A <num>` | mapper (0: amap, 1: &nf, 2: &simap) (experimental) | 0 |
| `-L <num>` | localization distances (0: unlimited) | 0 |
| `-R <num>` | level constraint (0: unlimited, 1: preserve level) | 0 |
| `-C <file>` | AIGER specifying external cares | — |
| `-V <num>` | the verbosity level | 1 |
| `-c` | check the equivalence | no |
| `-s` | toggle accumulating structural choices | no |
| `-d` | toggle using "dch" before mapping | yes |
| `-t` | toggle timing-driven re-wiring | no |
| `-h` | prints the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L147) · [`Abc_CommandAbc9Rewire`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4512)

Symbols in the handler · [`Gia_ManRewire`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4514) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4630)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
