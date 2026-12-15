# `minisat`

[简体中文](../../zh/commands/minisat.md)

Invoke MiniSat from ABC to check whether a set of Boolean constraints can hold at the same time.

## When to use

For a related task, see [`sat`](sat.md).

## Quick start

This entry cannot currently perform the operation.

## How it works

This entry returns command error code 1 immediately. It is distinct from solver status 1 in `print_status`, which denotes an unsatisfiable query.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

No short options are listed.

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L75) · [`Abc_CommandMinisat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L421)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [Glossary](../glossary.md)
