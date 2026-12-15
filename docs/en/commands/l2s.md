# `l2s`

[简体中文](../../zh/commands/l2s.md)

Capture potential loops using extra input and shadow registers, converting liveness violations into safety targets.

![Save a candidate state → Follow the state sequence → Return to the saved state · A repeated state can close a loop. The safety monitor must also check the liveness and fairness conditions on that loop. A repeat alone proves no violation.](../figures/l2s.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read properties.aig
l2s
```

## How it works

The `-1` mode omits shadow logic by assuming every loop is a self-loop. Avoid this assumption when longer cycles are possible.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
l2s [-1lsh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-1` | no shadow logic, presume all loops are self loops | — |
| `-s` | ignore safety assertions and assumptions | — |
| `-l` | ignore liveness and fairness outputs | — |
| `-h` | print command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L112) · [`Abc_CommandAbcLivenessToSafety`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1254)

Symbols in the handler · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1329) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1331) · [`Aig_ManRegNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1358) · [`Aig_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1527) · [`Saig_ManPiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1529)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
