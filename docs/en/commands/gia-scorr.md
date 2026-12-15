# `&scorr`

[简体中文](../../zh/commands/gia-scorr.md)

Find signals that agree over time and can be merged. Compare runs with matching initial conditions and induction depth.

![Equal initial assumptions → Check signals by induction → Merge proven matches](../figures/gia-scorr.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&scorr
&ps
```

Example output

```text
interlock : i/o =      1/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## How it works

The example’s two state bits are mutually exclusive, so the bad output stays zero. Reduction leaves no AND nodes and one output.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&scorr [-FCGXPSZ num] [-pkrecqowvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of timeframes in inductive case | 1 |
| `-C num` | the max number of conflicts at a node | 100 |
| `-G num` | the number of timeframes in the prefix | 0 |
| `-X num` | the number of iterations of little or no improvement | 0 |
| `-P num` | the number of concurrent processes | 1 |
| `-S num` | the number of flops in one partition | 0 |
| `-Z num` | the average flop include frequency | 0 |
| `-p` | toggle using partitioning for the input AIG | no |
| `-k` | toggle using constant correspondence | no |
| `-r` | toggle using implication rings during refinement | yes |
| `-e` | toggle using equivalences as choices | no |
| `-c` | toggle using circuit-based SAT solver | yes |
| `-q` | toggle quitting when PO is not a constant candidate | no |
| `-o` | toggle calling old engine | no |
| `-w` | toggle printing verbose info about equivalent flops | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L136) · [`Abc_CommandAbc9Scorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4132)

Symbols in the handler · [`Cec_ManScorrCorrespondence`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4134) · [`Gia_ManScorrDivideTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4135) · [`Gia_SignalCorrespondencePart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4136) · [`Cec_ManCorSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4142) · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4262)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
