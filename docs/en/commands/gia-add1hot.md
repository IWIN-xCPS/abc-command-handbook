# `&add1hot`

[简体中文](../../zh/commands/gia-add1hot.md)

Append one-hot constraints as outputs. They apply to registers in sequential circuits and primary inputs in combinational ones.

![Registers or inputs → Encode one-hot condition → Extra constraint outputs · For two signals, reject 11 with AND and 00 with NOR. A legal assignment drives both constraint outputs low.](../figures/gia-add1hot.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&add1hot
&ps
```

Example output

```text
pipeline : i/o =      1/      3(c=2)  ff =      2  and =       2  lev =    1 (   0.60)  mem = 0.01 MB
```

## How it works

In `i/o = 1/3(c=2)`, two of the three outputs are constraints, leaving one original property output.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&add1hot [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L129) · [`Abc_CommandAbc9Add1Hot`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3538)

Symbols in the handler · [`Gia_ManDupOneHot`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3561)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
