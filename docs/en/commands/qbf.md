# `qbf`

[简体中文](../../zh/commands/qbf.md)

Find parameters making a single-output combinational function true for every remaining input. Place parameters first in the input order.

![Choose a → Require a∧b for all b → b = 0 defeats every a · A parameter choice must work for every input. When b = 0 the output is 0 regardless of a, so no parameter works.](../figures/qbf.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
qbf -P 1 -I 3
```

Example output

```text
Implementation does not exist.  Total runtime =     0.01 sec
```

## How it works

The example asks whether some fixed `a` makes `a ∧ b` true for every `b`. Taking `b = 0` defeats any choice of `a`, explaining `Implementation does not exist`.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
qbf [-PI num] [-dvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | number of parameters p (should be the first PIs) | -1 |
| `-I num` | quit after the given iteration even if unsolved | 500 |
| `-d` | toggle dumping QDIMACS file instead of solving | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L78) · [`Abc_CommandQbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L285)

Symbols in the handler · [`Abc_NtkQbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L294) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L363)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
