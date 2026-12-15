# `&int2`

[简体中文](../../zh/commands/gia-int2.md)

Solve interpolation queries incrementally for one safety property. Use `-c` for extra checks on interpolants and the invariant.

![Interpolation queries → Reuse incremental solving → Check invariant with -c](../figures/gia-int2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&int2 -T 2
print_status
```

Example output

```text
IMC2: Property disproved.  Time =     0.00 sec
Status = 0  Frames = 2   CEX: Po =   0  Frame =   2  FF = 2  PI = 1  Bit =       5  1s =       3 (100.00 %)
```

## How it works

Here `Po = 0 Frame = 2` locates the violation at the first output in frame 2. Frames start at zero, so replay needs inputs for frames 0, 1 and 2.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&int2 [-TF <num>] [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T <num>` | time limit in seconds (0 = unlimited) | 0 |
| `-F <num>` | maximum suffix depth (0 = unlimited) | 0 |
| `-c` | toggle checking interpolants and the invariant | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L143) · [`Abc_CommandAbc9Int2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1950)

Symbols in the handler · [`Imc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1954) · [`Imc_ManPerform2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1984)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
