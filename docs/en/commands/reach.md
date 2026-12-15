# `reach`

[简体中文](../../zh/commands/reach.md)

Represent state sets with BDDs and explore reachability to check whether a sequential miter can signal failure.

![Initial states as a BDD → Explore successor states → Check for miter failure](../figures/reach.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
reach -T 3
```

Example output

```text
The miter is proved unreachable after 1 iterations.  Time =     0.01 sec
```

## How it works

This run proves the failure unreachable after one iteration. The reachable states `00`, `10` and `01` all exclude simultaneous high bits.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
reach [-TBF num] [-L file] [-proyvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T num` | approximate time limit in seconds (0=infinite) | 0 |
| `-B num` | max number of nodes in the intermediate BDDs | 50000 |
| `-F num` | max number of reachability iterations | 1000 |
| `-L file` | the log file name | no logging |
| `-p` | enable partitioned image computation | yes |
| `-r` | enable dynamic BDD variable reordering | yes |
| `-o` | toggles BDD variable reordering during image computation | yes |
| `-y` | skip checking property outputs | no |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L107) · [`Abc_CommandReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L166)

Symbols in the handler · [`Abc_NtkDarReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L173) · [`Bbr_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L176) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L269)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
