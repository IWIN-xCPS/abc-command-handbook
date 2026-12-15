# `rewire`

[简体中文](../../zh/commands/rewire.md)

Restructure ordinary-network logic by reconnecting signals and extracting shared terms. Run `strash` first for default AIG mode and use `-R 1` to preserve the depth bound.

![Hashed AIG → Reconnect shared terms → Depth bounded with -R 1](../figures/rewire.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
rewire -I 2 -T 2
print_stats
```

Example output

```text
Initial target    :    20 (AND2 =    20 Level =   7)
Iteration       1(1) :    20 (AND2 =    20 Level =   7) -> Iteration       2(1) :    20 (AND2 =    20 Level =   7) -> Total solving time =       0.00 sec
Cumulatively reduced area by 0.00 % (20 -> 20) after 2 iterations.
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  6
```

## How it works

Area stays at 20 ANDs in this run, while `print_stats` shows depth falling from seven levels to six. Reading only the 0% area reduction would miss the shorter path.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
rewire [-IEGDFLRMASTV <num>]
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
| `-M <num>` | optimization target | AIG |
| `-A <num>` | mapper (0: amap, 1: &nf, 2: &simap) (experimental) | 0 |
| `-L <num>` | localization distances (0: unlimited) | 0 |
| `-R <num>` | level constraint (0: unlimited, 1: preserve level) | 0 |
| `-C <file>` | AIGER specifying external cares | — |
| `-V <num>` | the verbosity level | 1 |
| `-d` | toggle perform "dch" before mapping | yes |
| `-t` | toggle timing-driven rewiring | no |
| `-c` | check the equivalence | no |
| `-h` | prints the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L122) · [`Abc_CommandRewire`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1914)

Symbols in the handler · [`Abc_ManRewire`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1916) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2035)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
