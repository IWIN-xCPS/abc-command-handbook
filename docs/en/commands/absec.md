# `absec`

[简体中文](../../zh/commands/absec.md)

Unroll sequential designs for a specified frame count and check combinational equivalence.

![Two sequential designs → Unroll the chosen frames → Check bounded equivalence](../figures/absec.svg)

## When to use

Use `-m` for two files. The default expects the current miter and may crash in an empty session.

## Quick start

```abc
absec -m -F 3 examples/flows/safe.blif examples/flows/safe.blif
```

Example output

```text
Networks are equivalent.  Time =     0.02 sec
```

## How it works

The handler records 1 only for a positive proof and −1 for other solver results. A −1 alone does not establish a mismatch.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
absec [-F num] [-mv] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the total number of timeframes to use | 2 |
| `-m` | toggles miter vs. two networks | miter |
| `-v` | toggles verbose output | no |
| `-h` | Show usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L111) · [`Abc_CommandAbSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L800)

Symbols in the handler · [`Abc_NtkDarAbSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L808) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L864)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
