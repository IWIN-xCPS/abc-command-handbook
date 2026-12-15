# `&reachp`

[简体中文](../../zh/commands/gia-reachp.md)

Partition transition logic before computing BDD reachability. For small designs, `-N 1` avoids excessive splitting with the default setting.

![Transition logic → Partition the relation → Compute BDD reachable set](../figures/gia-reachp.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&reachp -N 1 -T 2
```

Example output

```text
The miter is proved unreachable after 1 iterations.  Time =     0.00 sec
```

## How it works

The partition size cap is the integer quotient of the AND count and `-N`, which can be zero on a small circuit. The code checks the `-T` deadline for this step only after partitioning finishes.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&reachp [-NFT num] [-L file] [-rbyzdvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | partitioning value (MinVol=nANDs/N/2; MaxVol=nANDs/N) | 5 |
| `-B num` | Source · Set the BDD size limit | — |
| `-F num` | max number of reachability iterations | 10000000 |
| `-T num` | approximate time limit in seconds (0=infinite) | 0 |
| `-L file` | the log file name | no logging |
| `-r` | enable additional BDD var reordering before image | yes |
| `-b` | perform backward reachability analysis | no |
| `-y` | skip checking property outputs | no |
| `-z` | skip reachability (run preparation phase only) | no |
| `-d` | dump BDD of reached states into file "reached.blif" | no |
| `-v` | prints verbose information | no |
| `-w` | prints additional information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L126) · [`Abc_CommandAbc9ReachP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3529)

Symbols in the handler · [`Llb_ManReachMinCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3536) · [`Llb_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3539) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3640) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3645) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3646)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
