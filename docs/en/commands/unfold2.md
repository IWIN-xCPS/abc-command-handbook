# `unfold2`

[简体中文](../../zh/commands/unfold2.md)

Recover implicit constraints in a sequential AIG. Combine multiple targets into one output before functional extraction.

![Single sequential target → Extract over one frame → Expose implicit constraints](../figures/unfold2.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read folded.aig
unfold2
```

## How it works

Although the usage line shows `-F`, the handler fixes the depth at one frame. The available limits `-C` and `-P` bound SAT conflicts and constraint propagations respectively.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
unfold2 [-C num] [-P num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the max number of conflicts in SAT solving | 1000 |
| `-P num` | the max number of constraint propagations | 1000 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L89) · [`Abc_CommandUnfold2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L13)

Symbols in the handler · [`Abc_NtkDarUnfold2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L23) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L92)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
