# `inv_put`

[简体中文](../../zh/commands/inv_put.md)

Interpret the ordinary network as a candidate invariant.

![Ordinary network → Interpret logic as clauses → Candidate invariant](../figures/inv_put.svg)

## When to use

Match its variables to state bits and check inductiveness.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
inv_put
```

## How it works

Match candidate network inputs to the design’s register order. Run `inv_check` after import.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
inv_put [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L104) · [`Abc_CommandInvPut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1968)

Symbols in the handler · [`Wlc_NtkGetPut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1970)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
