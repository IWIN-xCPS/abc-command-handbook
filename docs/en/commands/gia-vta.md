# `&vta`

[简体中文](../../zh/commands/gia-vta.md)

Let each time frame retain a different set of gates. This suits a single-output sequential design whose dependencies change over time.

![Unroll the transition logic → Trace frame dependencies → Keep different gates per step](../figures/gia-vta.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&vta -F 3
```

Example output

```text
The ratio of abstracted objects is less than 0 % in frame 1.  Time =     0.00 sec
```

## How it works

The example requests three frames but reports the abstraction ratio in frame 1. Read the stop message to determine progress instead of relying on `-F`.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&vta [-FSPCLDETR num] [-A file] [-tradvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the max number of timeframes to unroll | 0 |
| `-S num` | the starting time frame (0=unused) | 0 |
| `-P num` | the number of previous frames for UNSAT core | 4 |
| `-C num` | the max number of SAT solver conflicts (0=unused) | 0 |
| `-L num` | the max number of learned clauses to keep (0=unused) | 1000 |
| `-D num` | delta value for learned clause removal | 200 |
| `-E num` | ratio percentage for learned clause removal | 70 |
| `-T num` | an approximate timeout, in seconds | 0 |
| `-R num` | minimum percentage of abstracted objects (0<=num<=100) | 0 |
| `-A file` | file name for dumping abstrated model | "vabs.aig" |
| `-t` | toggle using terminal variables | no |
| `-r` | toggle using rollback after the starting frames | no |
| `-a` | toggle refinement by adding one layers of gates | no |
| `-d` | toggle dumping abstracted model into a file | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L107) · [`Abc_CommandAbc9Vta`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2231)

Symbols in the handler · [`Abs_ParSetDefaults`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2235) · [`Gia_VtaPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2395)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
