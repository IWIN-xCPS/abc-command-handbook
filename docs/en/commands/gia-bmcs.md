# `&bmcs`

[简体中文](../../zh/commands/gia-bmcs.md)

Search sequential frames for failing outputs. Limit conflicts or parallel solvers, with at most four solvers in this build.

![Sequential graph → Solve successive frames → Identify failing outputs · Here one output is resolved because a failing trace was found, not because safety was proved.](../figures/gia-bmcs.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&bmcs -F 5
```

Example output

```text
Output 0 was asserted in frame  2 (solved 1 out of 1 outputs).  Time =     0.00 sec
```

## How it works

`solved 1 out of 1 outputs` counts resolved outputs. The preceding assertion at frame 2 identifies a property failure.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&bmcs [-PCFAT num] [-gcevwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | the number of parallel solvers | 1 |
| `-C num` | the SAT solver conflict limit | 0 |
| `-F num` | the maximum number of timeframes | 0 |
| `-A num` | the number of additional frames to unroll | 1 |
| `-T num` | approximate timeout in seconds | 0 |
| `-g` | toggle using Glucose 3.0 by Gilles Audemard and Laurent Simon | Satoko |
| `-c` | use CaDiCaL with the -g frame builder (one solver) | no |
| `-e` | toggle using variable eliminatation | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing information about unfolding | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L141) · [`Abc_CommandAbc9SBmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4945)

Symbols in the handler · [`Bmcs_ManPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4947) · [`Bmcg_ManPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4948) · [`Abc_CommandAbc9Bmcs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5055) · [`Bmcg_ManPerformCadical`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5069)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
