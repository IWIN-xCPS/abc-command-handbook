# `l2ssim`

[简体中文](../../zh/commands/l2ssim.md)

Run the simulation-oriented liveness-to-safety transformation. First ensure the design’s liveness and fairness outputs are recognized.

![Liveness and fairness ports → Transform with simulation → Compare added registers](../figures/l2ssim.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read properties.aig
l2ssim
```

## How it works

The command reports ports and registers before and after transformation. Compare the register lines to measure added state directly.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-1` | Source · Toggle a one-step loop | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L113) · [`Abc_CommandAbcLivenessToSafetySim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L754)

Symbols in the handler · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L775) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L777) · [`Aig_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L790) · [`Saig_ManPiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L792) · [`Saig_ManPoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L793)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
