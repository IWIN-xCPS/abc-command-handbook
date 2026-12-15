# `resub_unate`

[简体中文](../../zh/commands/resub_unate.md)

Use unateness to solve a resubstitution instance with separate limits on result nodes and binate divisors considered.

![Reusable input signals → Screen binate divisors → Seek a bounded-size result](../figures/resub_unate.svg)

## When to use

Try narrowing a resubstitution search when you can exploit monotonicity.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
resub_unate -L 8 -D 20 problem.pla
```

## How it works

Each existing problem input is a signal available for reuse. `-D 20` limits binate candidates considered during search and `-L 8` bounds new nodes in the solution.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
resub_unate [-LD <num>] [-svh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L num` | the limit on the number of nodes | 16 |
| `-D num` | the maximum number of binate divisors to consider | 50 |
| `-s` | toggle saving the result in the input file | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L74) · [`Abc_CommandResubUnate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L842)

Symbols in the handler · [`Gia_ManResubUnateOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L844) · [`Gia_ManToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L897) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L898) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L900)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
