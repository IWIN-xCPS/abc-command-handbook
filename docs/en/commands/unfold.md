# `unfold`

[简体中文](../../zh/commands/unfold.md)

Identify hidden constraints in a miter and expose them as separate outputs for inspection.

![Miter with hidden constraints → Extract conditions → Separate constraint outputs](../figures/unfold.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read folded.aig
unfold
```

## How it works

A single-output combinational miter follows a dedicated extraction path. With multiple combinational outputs, first decide whether combining them into one target is valid.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
unfold [-FCP num] [-savh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the max number of timeframes to consider | 1 |
| `-C num` | the max number of conflicts in SAT solving | 1000 |
| `-P num` | the max number of constraint propagations | 1000 |
| `-s` | toggle detecting structural constraints | no |
| `-a` | toggle fast implication detection | yes |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L87) · [`Abc_CommandUnfold`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L639)

Symbols in the handler · [`Abc_NtkDarUnfold`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L649) · [`Gia_ManDupWithConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L723) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L725) · [`Gia_ManFromAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L726) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L727)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
