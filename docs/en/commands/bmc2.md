# `bmc2`

[简体中文](../../zh/commands/bmc2.md)

Unroll sequential logic on demand to test bad outputs. Check earlier frames separately if starting later with `-S`.

![Check three frames → Try en = 1 twice → Frame 2 asserts bad · In bug.blif, q samples en and r samples the previous q. Both first become high in the third frame. A short safe prefix cannot prove safety.](../figures/bmc2.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc2 -F 3
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
```

## How it works

The pipeline starts at `00`. Two high inputs lead through `10` to `11`, so `frame 2` is the third sample.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
bmc2 [-SFTCGD num] [-L file] [-usvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | the starting time frame | 0 |
| `-F num` | the max number of time frames (0 = unused) | 0 |
| `-N num` | Source · Set the size bound `nSizeMax` | — |
| `-T num` | approximate runtime limit in seconds | 0 |
| `-C num` | the max number of conflicts at a node | 0 |
| `-G num` | the max number of conflicts globally | 0 |
| `-D num` | the delta in the number of nodes | 2000 |
| `-L file` | the log file name | no logging |
| `-r` | Source · Toggle rewriting | — |
| `-u` | toggle performing structural OR-decomposition | no |
| `-s` | toggle using Satoko by Bruno Schmitt | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L114) · [`Abc_CommandBmc2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1211)

Symbols in the handler · [`Abc_NtkDarBmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1230) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1381)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
