# `&solver2`

[简体中文](../../zh/commands/gia-solver2.md)

Forward arguments directly to an external solver.

![Solver arguments → Search local dir then PATH → Forward arguments directly](../figures/gia-solver2.svg)

## When to use

Supply the input file yourself because this command does not export the graph.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&solver2 problem.cnf
```

## How it works

The interface searches the working directory for `solver` before checking PATH. A lookup failure occurs before the solver reads the input.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&solver2 <args>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L128) · [`CmdCommandSolver2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L3000)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [Glossary](../glossary.md)
