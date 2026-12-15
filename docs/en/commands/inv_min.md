# `inv_min`

[简体中文](../../zh/commands/inv_min.md)

Try removing redundant clauses or literals from an invariant.

![Example invariant → Remove c or remove b → Check induction again · Removing clause c admits more states. Removing literal b from the first clause admits fewer. Either change can invalidate the proof.](../figures/inv_min.svg)

## When to use

Recheck the reduced result with inv_check.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
inv_min
```

## How it works

Dropping a clause weakens a conjunction. Dropping a literal from a clause strengthens it. Recheck induction after either change.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
inv_min [-lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | toggle minimizing literals rather than clauses | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L105) · [`Abc_CommandInvMin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2023)

Symbols in the handler · [`Pdr_InvMinimize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2025) · [`Pdr_InvMinimizeLits`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2026) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2051)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
