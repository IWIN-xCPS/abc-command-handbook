# `&bmc`

[简体中文](../../zh/commands/gia-bmc.md)

Unroll a bounded number of frames to find an input sequence violating a property. Inspect the stored witness after a hit.

![Frame 0 · reset → Frame 1 · capture en → Frame 2 · bad rises · The register updates are Q′ = en and R′ = Q. Two high inputs assert bad = Q ∧ R in frame 2 of bug.blif.](../figures/gia-bmc.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&bmc -F 5
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2.  Time =     0.00 sec
```

## How it works

With zero-based numbering, `frame 2` means output 0 can become 1 after two state transitions.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&bmc [-SFATK num] [-dscvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | the starting timeframe | 0 |
| `-F num` | the maximum number of timeframes | 0 |
| `-A num` | the number of additional frames to unroll | 50 |
| `-T num` | approximate timeout in seconds | 0 |
| `-K num` | the maximum cut size for CNF computation | 6 |
| `-d` | toggle dumping unfolded timeframes | no |
| `-s` | toggle synthesizing unrolled timeframes | no |
| `-c` | toggle using old CNF computation | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing information about unfolding | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L140) · [`Abc_CommandAbc9Bmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4694)

Symbols in the handler · [`Gia_ManBmcPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4802)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
