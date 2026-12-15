# `&solver`

[简体中文](../../zh/commands/gia-solver.md)

Pass the current GIA to an external solver via a temporary AIGER file appended as the last argument. Use only in a trusted, supported environment.

![Current GIA → Write temporary AIGER → Append path to solver call](../figures/gia-solver.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/lab/and2.blif
strash
&get
&solver
```

## How it works

The interface removes its temporary file after the call. Save the input AIG separately for independent reproduction.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&solver <args>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L127) · [`CmdCommandSolver`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2876)

Symbols in the handler · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2878)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
