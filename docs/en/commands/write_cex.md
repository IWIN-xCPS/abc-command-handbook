# `write_cex`

[简体中文](../../zh/commands/write_cex.md)

Write the solver's counterexample to a file to reproduce the first output mismatch.

![Ask SAT to make AND true → Both inputs must be 1 → Save the witness · The saved values witness one satisfying assignment. They must be interpreted using the same input ordering as the solved graph.](../figures/write_cex.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md) → [`strash`](strash.md) → [`sat`](sat.md)

## Quick start

```abc
read_truth 8
strash
sat
write_cex case.cex
```

Output files · `case.cex`

Example output

```text
SATISFIABLE    Time =     0.00 sec
```

## How it works

A combinational SAT witness is an input assignment. A sequential trace also needs the initial state and frame inputs in a compatible format.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
write_cex [-snmueocfzvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | always report a sequential CEX (cycle 0 for comb) | no |
| `-n` | write input names into the file | no |
| `-m` | minimize CEX by dropping don't-care values | no |
| `-u` | use fast SAT-based CEX minimization | no |
| `-e` | use high-effort SAT-based CEX minimization | no |
| `-o` | use old CEX minimization algorithm | no |
| `-c` | check generated CEX using ternary simulation | no |
| `-a` | print cex in AIGER 1.9 format | no |
| `-f` | enable printing flop values in each timeframe | no |
| `-z` | toggle using saved flop names | no |
| `-v` | enable verbose output | no |
| `-h` | print the help massage | — |
| `-x` | minimize using algorithm from cexinfo command | no |
| `-t` | extended header info when cex in AIGER 1.9 format | no |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L160) · [`IoCommandWriteCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3295)

Symbols in the handler · [`Abc_NtkDumpOneCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3404) · [`Abc_ObjName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3438)

[`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
