# `&fla`

[简体中文](../../zh/commands/gia-fla.md)

Combine register abstraction with PDR2 to check bad outputs. Normalize initialization to zero and handle separate constraint outputs first.

![Zero-initialized circuit → Abstract registers → Check bad outputs with PDR2](../figures/gia-fla.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&fla -F 3
```

Example output

```text
FLA completed 2 frames and proved abstraction derived in frame 1.  Time =     0.03 sec
```

## How it works

Here `completed 2 frames` reports progress. The words `derived in frame 1` identify the origin of the abstraction that was proved.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&fla [-FTCBMKNP <num>] [-prcqiwvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F <num>` | maximum BMC frames (0 = unlimited) | 0 |
| `-T <num>` | wall-time limit in seconds (0 = unlimited) | 0 |
| `-C <num>` | conflicts per query; limit ends BMC (0 = unlimited) | 0 |
| `-B <num>` | stable frames before PDR2 (with -q: default 2) | 0 |
| `-M <num>` | abstraction SAT mode (0..8, as in &abs) | 2 |
| `-K <num>` | CNF cut size (0=off, 3..6 leaves) | 4 |
| `-N <num>` | depth to start compact SAT numbering (0=off) | 0 |
| `-P <num>` | PDR2 mode (0=schedule, 1..5=experimental) | 0 |
| `-p` | toggle proof-based pruning | yes |
| `-r` | toggle starting with the existing flop map | no |
| `-c` | toggle refinement from PDR2 counterexamples | yes |
| `-q` | toggle concurrent PDR2 (requires pthreads and TLS) | no |
| `-i` | toggle removing unused abstraction inputs | yes |
| `-w` | toggle DRW rewriting before proving | no |
| `-v` | toggle per-frame statistics | no |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L99) · [`Abc_CommandAbc9Fla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1827)

Symbols in the handler · [`Fla_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1833) · [`Abs_ParSetDefaults`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1834) · [`Gia_ManConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1876) · [`Abs2_ManCheckZeroInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1881) · [`Gia_ManPerformFla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1887)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
