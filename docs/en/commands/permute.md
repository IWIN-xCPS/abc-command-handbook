# `permute`

[简体中文](../../zh/commands/permute.md)

Randomly permute interfaces or nodes using a fixed seed for repeatability. Restore correspondence before positional comparison.

![Original port indices → Shuffle with fixed seed → Same counts, new ordering](../figures/permute.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
permute -S 3
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

The permutation leaves ten inputs, three outputs and twenty ANDs. Unchanged counts do not imply that every index still refers to its original signal.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
permute [-S num] [-iofnxh] [-I filename] [-O filename] [-F filename] [-M filename]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | the random seed to generate permutations (0 <= num < INT_MAX) | -1 |
| `-I <filename>` | (optional) file with the input permutation | — |
| `-O <filename>` | (optional) file with the output permutation | — |
| `-F <filename>` | (optional) file with the flop permutation | — |
| `-M <filename>` | (optional) file with the resulting permutation of internal nodes | — |
| `-i` | toggle permuting primary inputs | yes |
| `-o` | toggle permuting primary outputs | yes |
| `-f` | toggle permuting flip-flops | yes |
| `-n` | toggle deriving new topological ordering of nodes | yes |
| `-x` | toggle permuting inputs based on their fanout count | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L147) · [`Abc_CommandPermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3002)

Symbols in the handler · [`Abc_NtkRestrashRandom`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3004) · [`Abc_NtkPermutePiUsingFanout`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3005) · [`Abc_NtkObjNumMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3114) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3146) · [`Abc_NtkPermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3152)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
