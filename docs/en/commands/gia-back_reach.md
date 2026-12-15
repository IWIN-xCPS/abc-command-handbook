# `&back_reach`

[简体中文](../../zh/commands/gia-back_reach.md)

Search predecessors of bad states by cofactoring the circuit. Supply a graph with one primary output.

![Bad states → Cofactor transition logic → Predecessor states](../figures/gia-back_reach.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&back_reach -F 4 -T 1
```

Example output

```text
Backward reachability converged after 0 iterations.  Runtime =     0.00 sec
Property holds.
```

## How it works

Fix a condition on the next state and look for current states that can produce it. `-F` bounds the depth of this backward search.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&back_reach [-FCT <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the limit on the depth of induction | 1000000 |
| `-C num` | the conflict limit at a node during induction | 1000000 |
| `-T num` | the timeout for property directed reachability | 10 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L121) · [`Abc_CommandAbc9BackReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3255)

Symbols in the handler · [`Gia_ManCofTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3257)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
