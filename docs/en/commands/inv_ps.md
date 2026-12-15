# `inv_ps`

[简体中文](../../zh/commands/inv_ps.md)

Summarize the invariant size and compare clause and literal counts before and after inv_min.

![Example invariant → Separate its two clauses → Count literal occurrences · The first clause contains two literals and the second one. Compare both counts when evaluating inv_min.](../figures/inv_ps.svg)

## When to use

Compare clause and literal counts before and after minimizing an invariant.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
inv_ps
```

## How it works

Clause count measures constraints while literal count measures variable occurrences in them. The counts can change independently.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
inv_ps [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L100) · [`Abc_CommandInvPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1730)

Symbols in the handler · [`Pdr_InvCounts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1732) · [`Wlc_NtkPrintInvStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1733) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1734) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1756)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
