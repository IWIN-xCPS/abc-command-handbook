# `&reachy`

[简体中文](../../zh/commands/gia-reachy.md)

Check sequential properties with an alternative nonlinear BDD reachability engine. Compare its node budget and convergence with `&reachn`.

![Sequential property → Nonlinear BDD search → Track convergence and size](../figures/gia-reachy.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&reachy -T 2
```

Example output

```text
The miter is proved unreachable after 1 iterations.  Time =     0.00 sec
```

## How it works

The default expands forward from initial states, while `-b` traces predecessors of bad states. Reaching an initial state during backward search establishes a violating path.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&reachy [-BCFT num] [-L file] [-bcryzvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-B num` | the max BDD size to introduce cut points | 100 |
| `-C num` | the max BDD size to reparameterize/cluster | 500 |
| `-F num` | max number of reachability iterations | 10000000 |
| `-T num` | approximate time limit in seconds (0=infinite) | 0 |
| `-L file` | the log file name | no logging |
| `-b` | enable using backward enumeration | no |
| `-c` | enable reparametrization clustering | no |
| `-r` | enable additional BDD var reordering before image | no |
| `-y` | skip checking property outputs | no |
| `-z` | skip reachability (run preparation phase only) | no |
| `-v` | prints verbose information | no |
| `-w` | Source · Toggle extra diagnostic output | — |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L132) · [`Abc_CommandAbc9ReachY`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3813)

Symbols in the handler · [`Llb_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3822) · [`Abc_CommandAbc9ReachN`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3914) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3927) · [`Llb_Nonlin4CoreReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3928) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3932)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
