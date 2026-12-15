# `indcut`

[简体中文](../../zh/commands/indcut.md)

Strengthen k-induction with properties extracted from local cuts to exclude spurious states that obstruct proof.

![Local cut functions → Add helper properties → Exclude spurious states](../figures/indcut.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `ic`

## Quick start

```abc
read examples/flows/safe.blif
strash
indcut -F 2
```

Example output

```text
*** BATCH 1:  Using 4-cuts.
Problem is inductive without strengthening.
```

## How it works

The log mentions four-input cuts, then reports `inductive without strengthening`. The original property already passes induction without extra cut properties.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
indcut [-FPCMLNB num] [-sbrtvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | number of time frames for induction (1=simple) | 1 |
| `-P num` | number of time frames in the prefix (0=no prefix) | 0 |
| `-C num` | the max number of clauses to use for strengthening | 5000 |
| `-M num` | the cut size (2 <= M <= 12) | 4 |
| `-L num` | the max number of levels for cut computation | 8 |
| `-N num` | the max number of cuts to compute at a node | 16 |
| `-B num` | the max number of invariant batches to try | 1 |
| `-s` | toggle increment cut size in each batch | no |
| `-b` | toggle enabling BMC check | yes |
| `-r` | toggle enabling register clauses | yes |
| `-t` | toggle proving target / computing don't-cares | yes |
| `-v` | toggle printing verbose information | no |
| `-w` | Source · Toggle extra diagnostic output | — |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L117) · [`Abc_CommandIndcut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2144)

Symbols in the handler · [`Abc_NtkDarClau`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2161)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
