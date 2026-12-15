# `runsat`

[简体中文](../../zh/commands/runsat.md)

Repeat randomized SAT solving on a CNF.

![CNF instance → Randomized solver runs → Compare outcomes](../figures/runsat.svg)

## When to use

Confirm that any selected external solver is installed and trusted first.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
runsat -k -I 2 examples/lab/tiny.cnf
```

## How it works

Select exactly one of `-k` and `-w` to call `kissat` or `walk` respectively. For a single check of the same CNF with a built-in solver, use `&glucose`.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
runsat [-I num] [-kwvh] <cnf_file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the number of iterations | 10 |
| `-k` | toggle using Kissat (binary name "kissat") | no |
| `-w` | toggle using WalkSat (binary name "walk") | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L74) · [`Abc_CommandRunSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L110)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [Glossary](../glossary.md)
