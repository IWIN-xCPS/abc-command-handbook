# `&rewire2`

[简体中文](../../zh/commands/gia-rewire2.md)

Stop rewiring after a specified run of non-improving iterations. An external care set must match the graph’s combinational interface.

![Candidate rewiring → Evaluate each change → Stop after stalled rounds](../figures/gia-rewire2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&rewire2 -I 2 -J 1 -T 2
&ps
```

Example output

```text
Initial target    :    20 (AND2 =    20 Level =   7)
Iteration       1(1) :    20 (AND2 =    20 Level =   7) -> Total solving time =       0.00 sec
Cumulatively reduced area by 0.00 % (20 -> 20) after 1 iterations.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

The `-I 2` cap permits two iterations, but `-J 1` stops at the first iteration without improvement. This example finishes after one iteration with 20 nodes.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&rewire2 [-IJEGDFLRMASTV <num>] [-C <file>] [-csdth]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | iterations (0: unlimited) | 100000 |
| `-J <num>` | stop after this many non-improving iterations (0: off) | 8 |
| `-E <num>` | the number of fanins to add to all nodes | 128 |
| `-G <num>` | the number of fanins to add to one node | 4 |
| `-D <num>` | the number of shared divisors to extract (-1: unlimited) | -1 |
| `-F <num>` | the limit on the fanin count at a node | 8 |
| `-S <num>` | the random seed (0: random, >= 1: user defined) | 1 |
| `-T <num>` | the timeout in seconds (0: unlimited) | 0 |
| `-M <num>` | target (0: AIG, 1: mapped) | aig |
| `-A <num>` | mapper (0: amap, 1: &nf, 2: &simap) (experimental) | 0 |
| `-L <num>` | localization distances (0: unlimited) | 0 |
| `-R <num>` | level constraint (0: unlimited, 1: preserve level) | 0 |
| `-C <file>` | AIGER specifying external cares | — |
| `-V <num>` | the verbosity level | 1 |
| `-c` | toggle internal equivalence checks | no |
| `-s` | toggle accumulating structural choices | no |
| `-d` | toggle using "dch" before mapping | yes |
| `-t` | toggle timing-driven re-wiring | no |
| `-h` | prints the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L148) · [`Abc_CommandAbc9Rewire2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4754)

Symbols in the handler · [`Abc_Rewire2ReadInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4765) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4841) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4893) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4894) · [`Gia_ManRewire2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4900)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
