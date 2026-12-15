# `l3s`

[简体中文](../../zh/commands/l3s.md)

Convert liveness checks to safety checks. In the multi-property mode each liveness target can have its own output to localize failures.

![Multiple liveness targets → Convert to safety checks → Separate failure outputs](../figures/l3s.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read properties.aig
l3s
```

## How it works

Use `-l` to keep safety outputs while ignoring liveness and fairness. The `-s` flag instead ignores safety assertions and assumptions.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
l3s [-1lsh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-1` | no shadow logic, presume all loops are self loops | — |
| `-s` | ignore safety assertions and assumptions | — |
| `-l` | ignore liveness and fairness outputs | — |
| `-h` | print command usage | — |
| `-f` | Source · Avoid this flag. The invalid branch exits the process | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L114) · [`Abc_CommandAbcLivenessToSafetyWithLTL`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2268)

Symbols in the handler · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2364) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2366) · [`Aig_ManRegNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2391) · [`Aig_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2532) · [`Saig_ManPiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2534)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
