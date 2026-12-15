# `&semi`

[简体中文](../../zh/commands/gia-semi.md)

Refine candidate equivalence classes by semi-formal search. Build sequential candidates with `&equiv -s` first, then use counterexamples to eliminate incorrect pairs.

![Classes from &equiv -s → Seek distinguishing traces → Separate disproved pairs](../figures/gia-semi.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&equiv`](gia-equiv.md)

## Quick start

The search stops early because too few candidates remain.

```abc
read examples/flows/bug.blif
strash
&get
&equiv -s
&semi -T 1
```

Example output

```text
Performing rounds of random simulation of 20 frames with 100 words.
Random simulation is stopped after 20 rounds.
Cec_ManSeqSemiformal: There are only trivial equiv candidates left (PO drivers). Quitting.
```

## How it works

Nodes in a class must separate if their values differ in any frame. In this small example only output drivers remain, so `only trivial equiv candidates left` signals early termination. This gives no safety proof for the circuit.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&semi [-WRFSMCT num] [-mdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of words to simulate | 31 |
| `-R num` | the max number of rounds to simulate | 200 |
| `-F num` | the max number of frames to unroll | 200 |
| `-S num` | the max number of rounds w/o refinement to stop | 3 |
| `-M num` | the min number of outputs of bounded SRM | 0 |
| `-C num` | the max number of conflicts at a node | 100 |
| `-T num` | approximate runtime limit in seconds | 0 |
| `-m` | toggle miter vs. any circuit | circuit |
| `-d` | toggle using two POs instead of XOR | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L128) · [`Abc_CommandAbc9Semi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2658)

Symbols in the handler · [`Cec_ManSmfSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2662) · [`Abc_CommandAbc9Resim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2762) · [`Cec_ManSeqSemiformal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2765)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&equiv`](gia-equiv.md) · [Glossary](../glossary.md)
