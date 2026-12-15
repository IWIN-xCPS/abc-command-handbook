# `&scorr2`

[简体中文](../../zh/commands/gia-scorr2.md)

Select a signal-correspondence engine through one entry point. This version defaults to the third engine, so record the selection.

![Sequential signal pairs → Select correspondence engine → Inspect verified pairs](../figures/gia-scorr2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&scorr2
&ps
```

Example output

```text
interlock : i/o =      1/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## How it works

Use `-o` for the original incremental path and `-/` for extended options. Fix the induction depth before changing engines.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&scorr2 [-FCSGXP num] [-ovhK/] [-krepcqiDIsY]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | number of induction frames (at least 1 for &scorr3/4) | 1 |
| `-C num` | max conflicts per node | 100, or 1000 with nonzero -S |
| `-G num` | prefix frames (allows prefix-dependent invariants) | 0 |
| `-X num` | BMC iteration limit and slow-refinement threshold | 0 |
| `-P num` | accept the legacy process count for compatibility (unused) | 1 |
| `-S num` | &scorr4 inductive constraints per query (1..1000000 = cap, -1 = all, 0 = off) | 0 |
| `-K` | toggle strict final fixed-point Kissat audit | no |
| `-Y` | toggle guarded CBS-first/TAS-rescue BMC policy | no |
| `-D` | toggle persistent dynamic SRM construction | yes |
| `-p` | toggle using partitioning for the input AIG | no |
| `-k` | toggle considering only constant candidates | no |
| `-r` | toggle using implication rings during refinement | yes |
| `-e` | toggle using equivalences as choices | no |
| `-c` | toggle using circuit-based SAT solver | yes |
| `-q` | toggle quitting when PO is not a constant candidate | no |
| `-i` | toggle incremental TFO-triggered re-proof | yes |
| `-I` | toggle persistent event-driven resimulation | yes |
| `-o` | toggle using the original incremental &scorr2 engine | no |
| `-s` | toggle skipping resimulation without a real CEX | yes |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage (use -/ for all options) | — |
| `-/` | Show the extended help | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L137) · [`Abc_CommandAbc9Scorr2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4350)

Symbols in the handler · [`Gia_ManScorrDivideTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4352) · [`Cec_ManCorSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4358) · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4483) · [`Gia_ManRegBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4483) · [`Gia_ManSweepWithBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4490)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
