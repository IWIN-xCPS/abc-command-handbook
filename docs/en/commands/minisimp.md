# `minisimp`

[简体中文](../../zh/commands/minisimp.md)

Originally intended to simplify a CNF formula before solving it.

## When to use

For a related task, see [`satoko`](satoko.md).

## Quick start

This entry cannot currently perform the operation.

## How it works

The disabled branch exits before reading a file. Check command availability before troubleshooting DIMACS syntax.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

No short options are listed.

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L76) · [`Abc_CommandMinisimp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L443)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [Glossary](../glossary.md)
