# `&super_prove`

[简体中文](../../zh/commands/gia-super_prove.md)

Combine simplification, proof and abstraction engines for difficult properties. Confirm the property outputs and initial states before budgeting effort.

![Verification target → Simplify and abstract → Apply proof engines](../figures/gia-super_prove.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/flows/safe.blif
strash
&get
&super_prove
```

## How it works

The engines can work on successive models. Record the final status and check any resulting trace on the original design.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&super_prove [-PTM <num>] [-E str] [-uirvsh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P <num>` | maximum solver workers (1..256) | 6 |
| `-T <num>` | total time limit in seconds | 110 |
| `-M <num>` | estimated MiB per BMC lane (0 = unlimited) | 8192 |
| `-E <str>` | select one engine experiment | auto |
| `-u` | toggle word-level miter construction and UFAR/PDR2 | no |
| `-i` | toggle shared sequential property isomorphism | yes |
| `-r` | toggle balance-free rewriting | yes |
| `-v` | toggle reporting engine progress | no |
| `-s` | toggle silent result reporting | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L138) · [`Abc_CommandAbc9SuperProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4264)

Symbols in the handler · [`Cec_ManSuperSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4269) · [`Cec_ManSuperEngineId`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4311) · [`Wlc_NtkPoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4330) · [`Wlc_ObjRange`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4331) · [`Wlc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4331)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
