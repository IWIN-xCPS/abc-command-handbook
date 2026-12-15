# `&scorr4`

[简体中文](../../zh/commands/gia-scorr4.md)

Compute sequential correspondence using the fourth engine. Align conflict budgets when comparing with the third engine because the defaults differ.

![Sequential candidates → Engine 4 with conflict cap → Compare with engine 3](../figures/gia-scorr4.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&scorr4
&ps
```

Example output

```text
interlock : i/o =      1/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## How it works

The conflict budget applies per node. `-C 0` removes the cap. Candidates left open by a budget still require verification.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&scorr4 [-FCS num] [-rkvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of timeframes in inductive case (at least 1) | 1 |
| `-C num` | max conflicts at a node (0 = unlimited) | 1000 |
| `-S num` | max inductive side constraints per query (0=none, -1=all) | 4 |
| `-r` | toggle level-preserving &drw preprocessing | no |
| `-k` | toggle Kissat base/step audits and CEC of optional rewriting | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L139) · [`Abc_CommandAbc9Scorr4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4632)

Symbols in the handler · [`Cec_ManLSCorrespondence4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4634) · [`Cec_ManCorSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4638) · [`Gia_ManRegBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4670)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
