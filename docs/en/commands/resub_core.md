# `resub_core`

[简体中文](../../zh/commands/resub_core.md)

Search one resubstitution instance over several rounds.

![Single-output PLA → Search over several rounds → Install solution if found](../figures/resub_core.svg)

## When to use

The input stays intact unless `-s` requests writing the result back.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
resub_core -I 2 -R 2 problem.pla
```

## How it works

The backend expects a single-output PLA problem. A successful solution replaces the current ordinary network even with file saving `-s` turned off.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
resub_core [-IR <num>] [-svh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the number of iterations | 1 |
| `-R num` | the number of rounds in each iteration | 1 |
| `-s` | toggle saving the result in the input file | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L75) · [`Abc_CommandResubCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L930)

Symbols in the handler · [`Supp_ManSolveOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L932) · [`Gia_ManToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L985) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L986) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L988)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
