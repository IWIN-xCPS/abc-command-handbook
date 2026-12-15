# `&srm2`

[简体中文](../../zh/commands/gia-srm2.md)

Retain cross-partition correspondences in a graph with established classes and derive a reduced model for the two sides.

![Two graph partitions → Keep cross-partition pairs → Reduced comparison model](../figures/gia-srm2.svg)

## When to use

Use it to focus a comparison on candidate equivalences between two partitions.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&srm2 sideA.aig sideB.aig
```

## How it works

With cross-partition relationships selected, internal class members need not become comparison targets. Verify the split first.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&srm2 [-abvh] <PartA_FileName> <PartB_FileName>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle using latches only in PartA | no |
| `-b` | toggle using latches only in PartB | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L133) · [`Abc_CommandAbc9Srm2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3374)

Symbols in the handler · [`Gia_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3420) · [`Gia_ManFilterEquivsForSpeculation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3428) · [`Gia_ManSpecReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3435) · [`Gia_ManSeqStructSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3439) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3442)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
