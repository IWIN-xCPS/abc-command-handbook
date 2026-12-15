# `&srm`

[简体中文](../../zh/commands/gia-srm.md)

Turn candidate correspondences into a speculatively reduced model. Initialize candidates with `&equiv -s`. Protect any existing `gsrm.aig` before using the default filename.

![Candidate correspondences → Build speculative model → Write gsrm.aig by default](../figures/gia-srm.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&equiv`](gia-equiv.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&equiv -s
&srm
```

Output files · `gsrm.aig`

Example output

```text
Performing rounds of random simulation of 20 frames with 100 words.
Random simulation is stopped after 20 rounds.
Speculatively reduced model has no primary outputs.
Speculatively reduced model was written into file "gsrm.aig".
i/o =      1/      2  ff =      2  and =       1  lev =    1
```

## How it works

Merging candidate nodes creates outputs to check their proposed relations. This example warns about missing primary outputs, then still writes `gsrm.aig`. Check that the desired obligations survived before using the file in a proof.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&srm [-A file] [-drsfcvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A file` | file name for dumping speculative-reduced model | "gsrm.aig" |
| `-d` | toggle creating dual-output miter | no |
| `-r` | toggle writing reduced network for synthesis | no |
| `-s` | toggle using speculation at the internal nodes | yes |
| `-f` | toggle filtering to remove redundant equivalences | no |
| `-c` | toggle using combinational speculation | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L132) · [`Abc_CommandAbc9Srm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3254)

Symbols in the handler · [`Cec4_ManSimulateOnlyTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3310) · [`Gia_ManCombSpecReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3312) · [`Gia_ManSpecReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3320) · [`Gia_ManSeqStructSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3325) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3328)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&equiv`](gia-equiv.md) · [Glossary](../glossary.md)
