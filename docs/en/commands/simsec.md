# `simsec`

[简体中文](../../zh/commands/simsec.md)

Exploit structural similarity to check sequential equivalence when two implementations retain substantial matching logic.

![Similar sequential designs → Exploit matching structure → Test sequential equivalence](../figures/simsec.svg)

## When to use

Take advantage of matching internal structures when comparing two sequential designs.

## Quick start

```abc
simsec -m examples/flows/safe.blif examples/flows/safe.blif
```

Example output

```text
Performing sequential verification using structural similarity.
interlock       : pi =     1  po =     1  lat =     2  and =       3  lev =   1
interlock       : pi =     1  po =     1  lat =     2  and =       3  lev =   1
…
Miter has 1 outputs. Const0 = 1.  NonConst0 = 0.  Undecided = 0.
Verification successful.  Time =     0.00 sec
```

## How it works

The default expects the current sequential miter. Use `-m` for two files and treat `UNDECIDED` as a remaining proof obligation, with no demonstrated mismatch.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
simsec [-FD num] [-mcyv] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the limit on the depth of induction | 1 |
| `-D num` | the distance for extending islands | 0 |
| `-c` | uses partial vs. full signal correspondence | partial |
| `-y` | dumps speculatively reduced miter of the classes | no |
| `-m` | toggles miter vs. two networks | miter |
| `-v` | toggles verbose output | yes |
| `-h` | Show usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L112) · [`Abc_CommandSimSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L907)

Symbols in the handler · [`Abc_NtkDarSimSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L916) · [`Ssw_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L921) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L987)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
