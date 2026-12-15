# `&chainbmc`

[简体中文](../../zh/commands/gia-chainbmc.md)

Chain bounded searches and track which outputs still lack a failing trace. A sequential input is required.

![Unresolved outputs → Run bounded searches → Track outputs with no witness · One output can have multiple witnesses. Count failing outputs separately from collected traces.](../figures/gia-chainbmc.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&chainbmc -F 4
```

Example output

```text
Completed a CEX chain with 1 segments, 2 frames, and 1 failed POs (out of 1). Total number of CEXes collected = 2.
```

## How it works

The chain has one segment, two frames and one failing output. The final count of two collected witnesses measures a different quantity.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&chainbmc [-FC <num>] [-vwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F <num>` | the max number of timeframes (0 = unused) | 200 |
| `-C <num>` | the max number of conflicts (0 = unused) | 0 |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing even more information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L145) · [`Abc_CommandAbc9ChainBmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5104)

Symbols in the handler · [`Bmc_ChainTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5106)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
