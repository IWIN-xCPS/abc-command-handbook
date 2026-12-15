# `inv_print`

[简体中文](../../zh/commands/inv_print.md)

Print the stored inductive invariant to relate its clauses to register conditions.

![Example clause → Make both literals false → Identify an excluded state · A state violates a clause only if every literal is false. Here the clause excludes q₀q₁ = 01.](../figures/inv_print.svg)

## When to use

Use it to see which register assignments an invariant rules out.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
inv_print
```

## How it works

Each clause excludes a set of state assignments. Use literal polarities to recover the excluded register combinations.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
inv_print [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L101) · [`Abc_CommandInvPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1785)

Symbols in the handler · [`Pdr_InvPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1787) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1803) · [`Abc_CommandInvPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1805)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
