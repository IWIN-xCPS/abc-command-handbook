# `dprove`

[简体中文](../../zh/commands/dprove.md)

Try to prove bad outputs unreachable in a sequential miter by combining sequential simplification and verification passes.

![Sequential miter → Simplify and check → Read final proof status](../figures/dprove.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
dprove -T 3
```

Example output

```text
No output failed in 19 frames.  Time =     0.00 sec
Reached limit on the number of timeframes (20).
Networks are equivalent.  Time =     0.00 sec
```

## How it works

One stage reaches its 20-frame limit here, yet the final result reports equivalence. Distinguish a subroutine’s stop message from the overall verification result.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
dprove [-AEFCGDVBRT num] [-L file] [-cbarmfijoupvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggles using CEC before attempting SEC | yes |
| `-b` | toggles using BMC before attempting SEC | yes |
| `-A num` | the limit on the depth of BMC | 20 |
| `-E num` | the conflict limit during BMC | 2000 |
| `-F num` | the limit on the depth of induction | 4 |
| `-C num` | the conflict limit at a node during induction | 1000 |
| `-G num` | the global conflict limit during induction | 5000000 |
| `-D num` | the conflict limit during interpolation | 10000 |
| `-V num` | the flop count limit for BDD-based reachablity | 150 |
| `-B num` | the BDD size limit in BDD-based reachablity | 50000 |
| `-R num` | the max number of reachability iterations | 1000000 |
| `-T num` | the timeout for property directed reachability | 60 |
| `-L file` | the log file name | no logging |
| `-a` | toggles the use of phase abstraction | no |
| `-r` | toggles forward retiming at the beginning | yes |
| `-m` | toggles min-register retiming | yes |
| `-f` | toggles the internal use of fraiging | yes |
| `-i` | toggles the use of induction | yes |
| `-j` | toggles the use of interpolation | yes |
| `-k` | toggles applying interpolation to each output | no |
| `-o` | toggles using BDD variable reordering during image computation | yes |
| `-u` | toggles reading back unsolved reduced sequential miter | no |
| `-p` | toggles trying property directed reachability in the end | yes |
| `-w` | toggles additional verbose output | no |
| `-v` | toggles verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L110) · [`Abc_CommandDProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L537)

Symbols in the handler · [`Fra_SecSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L546) · [`Abc_NtkDarProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L547) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L741) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L748)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
