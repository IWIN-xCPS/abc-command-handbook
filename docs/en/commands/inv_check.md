# `inv_check`

[简体中文](../../zh/commands/inv_check.md)

Check the stored invariant for inductiveness against the design in the GIA workspace.

![Cover all initial states → Close under every transition → Exclude bad states · I denotes the candidate invariant and T the transition relation. Passing only the initial-state check leaves later cycles unverified.](../figures/inv_check.svg)

## When to use

Check whether a candidate invariant is preserved from one state to the next.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
inv_check
```

## How it works

A safety invariant contains initial states, is closed under transitions and excludes bad states. All three obligations matter.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
inv_check [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L102) · [`Abc_CommandInvCheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1830)

Symbols in the handler · [`Pdr_InvCheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1833) · [`Abc_CommandInvMin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1851) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1854)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
