# `&gla`

[简体中文](../../zh/commands/gia-gla.md)

Use one gate map across time frames and refine the retained logic using proofs and counterexamples.

![Shared gate map → Use proofs and traces → Refine across frames](../figures/gia-gla.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&gla -F 3
```

Example output

```text
GLA finished 3 frames and produced a 1-stable abstraction.  Time =     0.01 sec
```

## How it works

The run processes three frames. The label `1-stable` describes the abstraction’s stability. It gives no unbounded safety guarantee for the original design.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&gla [-FSCMDETRQPB num] [-AL file] [-fardmnscbpquwvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the max number of timeframes to unroll | 0 |
| `-S num` | the starting time frame (0=unused) | 0 |
| `-C num` | the max number of SAT solver conflicts (0=unused) | 0 |
| `-M num` | the max number of learned clauses to keep (0=unused) | 1000 |
| `-D num` | delta value for learned clause removal | 200 |
| `-E num` | ratio percentage for learned clause removal | 70 |
| `-T num` | an approximate timeout, in seconds | 0 |
| `-R num` | stop when abstraction size exceeds num % (0<=num<=100) | 0 |
| `-Q num` | stop when abstraction size exceeds num % during refinement (0<=num<=100) | 0 |
| `-P num` | maximum percentage of added objects before a restart (0<=num<=100) | 30 |
| `-B num` | the number of stable frames to call prover or dump abstraction | 2 |
| `-A file` | file name for dumping abstrated model (&gla -d) or abstraction map (&gla -m) | — |
| `-L file` | the log file name | no logging |
| `-t` | Source · Toggle terminal variables via `fUseTermVars` | — |
| `-f` | toggle propagating fanout implications | yes |
| `-a` | toggle refinement by adding one layers of gates | no |
| `-r` | toggle using improved refinement heuristics | no |
| `-d` | toggle dumping abstracted model into a file | no |
| `-m` | toggle dumping abstraction map into a file | no |
| `-n` | toggle using new algorithms | yes |
| `-s` | toggle skipping previously proved timeframes | no |
| `-c` | toggle using naive (2-input AND node) CNF encoding | no |
| `-b` | toggle CNF construction without hashing | no |
| `-p` | toggle using full-proof for UNSAT cores | no |
| `-q` | toggle calling the prover | no |
| `-u` | toggle enabling simplifation before calling the prover | no |
| `-w` | toggle printing more verbose information | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L106) · [`Abc_CommandAbc9Gla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1927)

Symbols in the handler · [`Abs_ParSetDefaults`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1932) · [`Gia_ManPerformGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2151) · [`Gia_ManPerformGlaOld`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2153) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2157) · [`Gia_ManForEachPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2164)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
