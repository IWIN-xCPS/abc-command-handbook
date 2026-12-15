# `fold2`

[简体中文](../../zh/commands/fold2.md)

Fold constraint outputs into a sequential AIG through an alternative implementation. The help synopsis prints `fold` for the command `fold2`.

![Sequential AIG → Fold tagged constraints → Property includes conditions](../figures/fold2.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read constrained.aig
fold2
```

## How it works

The sequential graph must already contain constraints. Although the synopsis lists `-c`, this revision’s switch handles only `-v` and `-h`.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
fold2 [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L90) · [`Abc_CommandFold2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L124)

Symbols in the handler · [`Abc_NtkDarFold2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L130) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L162)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
