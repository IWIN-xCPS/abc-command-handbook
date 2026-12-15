# `nck`

[简体中文](../../zh/commands/nck.md)

Build combinational signals for stabilization analysis. Some paths read k from standard input, so check interaction requirements before batching.

![Sequential design → Supply k when prompted → Build stabilization signals](../figures/nck.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read stabilization.aig
nck
```

## How it works

The prompt `Enter parameterizedCombK` requests an integer. Input failure yields a diagnostic. The prompt itself contains no computed result.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
nck [-cmgCh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | Source · Select safety invariants | — |
| `-m` | Source · Discover monotone signals | — |
| `-C` | Source · Select safety properties and don’t-cares | — |
| `-g` | Source · Select safety properties with supplied don’t-cares | — |
| `-h` | print usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L87) · [`Abc_CommandNChooseK`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L718)

Symbols in the handler · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L771) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L772) · [`Aig_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L792) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L793) · [`Abc_NtkCreateCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L796)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
