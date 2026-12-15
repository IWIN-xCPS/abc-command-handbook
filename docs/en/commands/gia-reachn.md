# `&reachn`

[简体中文](../../zh/commands/gia-reachn.md)

Use a nonlinear quantification schedule to control intermediate BDD sizes during successor computation.

![Transition BDDs → Schedule quantification → Limit intermediate size](../figures/gia-reachn.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&reachn -T 2
```

Example output

```text
The miter is proved unreachable after 1 iterations.  Time =     0.01 sec
```

## How it works

This example reports `proved unreachable` after one iteration, ruling out a path to a bad state. Setting `-F 1` only caps the iteration count and cannot guarantee such a proof.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&reachn [-BFT num] [-L file] [-ryzvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-B num` | the BDD node increase when hints kick in | 10000000 |
| `-F num` | max number of reachability iterations | 10000000 |
| `-T num` | approximate time limit in seconds (0=infinite) | 0 |
| `-L file` | the log file name | no logging |
| `-r` | enable additional BDD var reordering before image | yes |
| `-y` | skip checking property outputs | no |
| `-z` | skip reachability (run preparation phase only) | no |
| `-v` | prints verbose information | no |
| `-w` | Source · Toggle extra diagnostic output | — |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L129) · [`Abc_CommandAbc9ReachN`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3681)

Symbols in the handler · [`Llb_NonlinCoreReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3688) · [`Llb_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3691) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3775) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3780) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3781)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
