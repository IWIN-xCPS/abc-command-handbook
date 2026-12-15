# `xsat`

[简体中文](../../zh/commands/xsat.md)

Read and solve a DIMACS file directly to check satisfiability of an exported CNF independently.

![Unit clause forces x₂ → x₁ ∨ ¬x₂ forces x₁ → Two propagations, no branches](../figures/xsat.svg)

## When to use

Check a CNF formula independently after exporting it from a circuit.

## Quick start

```abc
xsat examples/lab/tiny.cnf
```

Example output

```text
==========================================[ BLACK MAGIC ]================================================
|                                |                                |                                     |
| - Restarts:                    | - Reduce Clause DB:            | - Minimize Asserting:               |
…
propagations  :          2
SATISFIABLE    Time =     0.00 sec
```

## How it works

The unit clause `2 0` forces variable 2 true, then `1 -2 0` forces variable 1 true. This explains the two propagations and zero decisions.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
xsat [-CILDE num] [-hv]<file>.cnf
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | limit on the number of conflicts | 0 |
| `-I num` | limit on the number of inspections | 0 |
| `-L num` | starting value for learned clause removal | 0 |
| `-D num` | delta value for learned clause removal | 0 |
| `-E num` | ratio percentage for learned clause removal | 0 |
| `-h` | print the command usage | — |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L81) · [`Abc_CommandXSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L806)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [Glossary](../glossary.md)
