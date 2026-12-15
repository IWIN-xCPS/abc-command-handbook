# `qvar`

[简体中文](../../zh/commands/qvar.md)

Quantify a selected variable. Existential quantification ORs its two cofactors and universal quantification ANDs them.

![Start with a ∧ b → Compute both cofactors → Eliminate a by OR or AND · The example existentially quantifies a. At least one choice of a works exactly when b is 1, leaving a direct wire to b.](../figures/qvar.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
qvar -I 0
print_stats
```

Example output

```text
and2                          : i/o =    2/    1  lat =    0  and =      0  lev =  0
```

## How it works

Eliminating `a` from `a ∧ b` gives cofactors 0 and `b`. Their OR is `b`, leaving no AND nodes.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
qvar [-I num] [-uvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the zero-based index of a variable to quantify | 0 |
| `-u` | toggle universal quantification | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L144) · [`Abc_CommandQuaVar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3078)

Symbols in the handler · [`Abc_NtkQuantify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3082) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3122) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3129) · [`Abc_NtkCleanData`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3132) · [`Abc_AigCleanup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3133)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
