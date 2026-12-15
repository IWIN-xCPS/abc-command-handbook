# `&reachm`

[简体中文](../../zh/commands/gia-reachm.md)

Organize BDD reachability by a dependency matrix, iterating successor sets and testing for bad states.

![Dependency matrix → Compute BDD successors → Check for bad states](../figures/gia-reachm.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&reachm -T 2
```

Example output

```text
The miter is proved unreachable after 1 iterations.  Time =     0.01 sec
```

## How it works

The dependency matrix shows which transition partitions use each variable. A variable can be eliminated after its last dependent partition has been processed, and `-w` prints the matrix.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&reachm [-TBFCHS num] [-L file] [-ripcsyzvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T num` | approximate time limit in seconds (0=infinite) | 0 |
| `-B num` | max number of nodes in the intermediate BDDs | 10000000 |
| `-F num` | max number of reachability iterations | 10000000 |
| `-C num` | max number of variables in a cluster | 20 |
| `-H num` | max number of hints to use | 0 |
| `-S num` | the number of the starting hint | 0 |
| `-L file` | the log file name | no logging |
| `-r` | enable dynamic BDD variable reordering | yes |
| `-i` | enable extraction of inductive constraints | no |
| `-p` | enable partitions for internal cut-points | no |
| `-c` | enable clustering of partitions | no |
| `-s` | enable scheduling of clusters | no |
| `-y` | skip checking property outputs | no |
| `-z` | skip reachability (run preparation phase only) | no |
| `-v` | prints verbose information | no |
| `-w` | prints dependency matrix | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L123) · [`Abc_CommandAbc9ReachM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3348)

Symbols in the handler · [`Llb_ManModelCheckGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3354) · [`Llb_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3357) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3490)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
