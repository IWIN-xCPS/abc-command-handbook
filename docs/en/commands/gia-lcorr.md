# `&lcorr`

[简体中文](../../zh/commands/gia-lcorr.md)

Find registers that remain equivalent during legal sequential behavior and reduce the state representation before property checking.

![Registers on legal traces → Prove state correspondence → Reduce the state vector · Matching reset values start the induction. Preservation for every input keeps both bits equal on every cycle.](../figures/gia-lcorr.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&lcorr
&ps
```

Example output

```text
interlock : i/o =      1/      1  ff =      2  and =       3  lev =    1 (   1.00)  mem = 0.00 MB
```

## How it works

Two registers can share a state bit if they start equal and equality implies equality on the next cycle. The example’s `ff = 2` means two state bits remain.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&lcorr [-FCPX num] [-rcvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of timeframes in inductive case | 1 |
| `-C num` | the max number of conflicts at a node | 100 |
| `-P num` | the number of timeframes in the prefix | 0 |
| `-X num` | the number of iterations of little or no improvement | 0 |
| `-r` | toggle using implication rings during refinement | yes |
| `-c` | toggle using circuit-based SAT solver | yes |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing verbose info about equivalent flops | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L135) · [`Abc_CommandAbc9Lcorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4009)

Symbols in the handler · [`Cec_ManCorSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4014) · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4086) · [`Gia_ManRegBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4086) · [`Gia_ManSweepWithBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4093) · [`Cec_ManLSCorrespondence`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4102)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
