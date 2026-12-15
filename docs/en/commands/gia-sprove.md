# `&sprove`

[简体中文](../../zh/commands/gia-sprove.md)

Coordinate sequential checking strategies when one engine has exhausted its budget without a decision.

![Sequential property → Coordinate proof strategies → Inspect combined outcome](../figures/gia-sprove.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/flows/bug.blif
strash
&get
&sprove -P 1 -T 5
```

## How it works

Strategies can simplify targets before handing them to a prover. Check the final status of every property.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&sprove [-PTUW num] [-C str] [-R file] [-usvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | the number of concurrent processes (1 <= num <= 6) | 6 |
| `-T num` | first-stage timeout for proving original and scnew reduction | 3 |
| `-U num` | second-stage proving timeout on optimized miter | 10 |
| `-C str` | with -u, pass this option string to internal %ufar | — |
| `-W num` | late-stage timeout for optimization and final proving | 100 |
| `-R str` | dump replay/trace file for later execution by &sprove2 | — |
| `-u` | enable concurrent UFAR on word-level design (uses internal %blast + &miter -x) | — |
| `-s` | enable silent computation (no reporting) | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing more verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L137) · [`Abc_CommandAbc9SProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4402)

Symbols in the handler · [`Wlc_NtkBitBlast`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4517) · [`Gia_ManTransformMiter2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4531) · [`Cec_GiaProveTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4555)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
