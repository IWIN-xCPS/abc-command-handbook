# `&bcore`

[简体中文](../../zh/commands/gia-bcore.md)

Extract an UNSAT core for one output at one bounded frame. Both indices start at zero and a satisfiable instance has no such core.

![Output O at frame F → Prove assertion impossible → UNSAT core if proved · For clauses x, ¬x and c, the first two already contradict each other. A core need not include c.](../figures/gia-bcore.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&bcore -F 2 -O 0 core.txt
```

Output files · `core.txt`

## How it works

The solver extracts clauses sufficient for a contradiction from its proof. The resulting core need not have minimum size.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&bcore [-FOTV num] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the zero-based index of a timeframe | 10 |
| `-O num` | the zero-based index of a primary output | 0 |
| `-T num` | approximate timeout in seconds | 0 |
| `-V file` | file name with AIG IDs of pivot variables | no pivots |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L146) · [`Abc_CommandAbc9BCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5190)

Symbols in the handler · [`Bmc_ManBCorePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5292)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
