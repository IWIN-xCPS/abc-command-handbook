# `bmc3`

[简体中文](../../zh/commands/bmc3.md)

Unroll dynamically and solve by frame, with support for tracking counterexamples across outputs. Fold separate constraints into the property first.

![Candidate inputs in bug.blif → Query bad in each frame → Output 0 fails at frame 2 · Each SAT query asks whether some input history can assert an output. A witness gives the input sequence to replay.](../figures/bmc3.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc3 -F 3
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.02 sec
```

## How it works

Output 0 fires in frame 2 here. Enable all-output solving and counterexample storage to retain per-output traces for `dropsat`.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
bmc3 [-SFTHGCDJIPQR num] [-LW file] [-axdursgvzh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | the starting time frame | 0 |
| `-F num` | the max number of time frames (0 = unused) | 0 |
| `-T num` | runtime limit, in seconds | 0 |
| `-H num` | runtime limit per output, in milliseconds (with "-a") | 0 |
| `-G num` | runtime gap since the last CEX, in seconds | 0 |
| `-C num` | max conflicts at an output | 0 |
| `-D num` | max conflicts after jumping (0 = infinity) | 0 |
| `-J num` | the number of timeframes to jump (0 = not used) | 0 |
| `-I num` | the number of PIs to abstract | 0 |
| `-P num` | the max number of learned clauses to keep (0=unused) | 10000 |
| `-Q num` | delta value for learned clause removal | 2000 |
| `-R num` | percentage to keep for learned clause removal | 80 |
| `-L file` | the log file name | no logging |
| `-W file` | the log file name with per-output details | no logging |
| `-a` | solve all outputs (do not stop when one is SAT) | no |
| `-x` | toggle storing CEXes when solving all outputs | no |
| `-d` | toggle dropping (replacing by 0) SAT outputs | no |
| `-u` | toggle performing structural OR-decomposition | not |
| `-r` | toggle disabling periodic restarts | no |
| `-s` | toggle using Satoko by Bruno Schmitt | no |
| `-g` | toggle using Glucose 3.0 by Gilles Audemard and Laurent Simon | no |
| `-v` | toggle verbose output | no |
| `-z` | toggle suppressing report about solved outputs | no |
| `-h` | print the command usage | — |
| `-c` | toggle using CaDiCaL by Armin Biere, University of Freiburg | no |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L115) · [`Abc_CommandBmc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1412)

Symbols in the handler · [`Abc_NtkDarBmc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1414) · [`Saig_ParBmcSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1422) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1629) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1643) · [`Abc_NtkDropSatOutputs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1653)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
