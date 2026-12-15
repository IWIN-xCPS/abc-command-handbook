# `inv_get`

[简体中文](../../zh/commands/inv_get.md)

Convert a PDR invariant into an ordinary network.

![PDR invariant → Convert clauses to logic → Ordinary network](../figures/inv_get.svg)

## When to use

Clauses extracted from an undecided run need separate checking.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
inv_get
```

## How it works

Viewing the invariant as a Boolean function of state bits makes it accessible to ordinary network inspection commands.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
inv_get [-fvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-f` | toggle reading flop names from the &-space | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L103) · [`Abc_CommandInvGet`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1891)

Symbols in the handler · [`Wlc_NtkGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1893) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1895) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1915)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
