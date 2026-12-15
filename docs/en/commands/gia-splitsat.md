# `&splitsat`

[简体中文](../../zh/commands/gia-splitsat.md)

Split a CNF problem by randomized variable selection and solve the cases. Compare seeds to study how the search changes.

![CNF clauses → Pick a random split variable → Solve the two polarities](../figures/gia-splitsat.svg)

## When to use

For a difficult SAT instance, try fixing a few variables to split the search into smaller problems.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&splitsat examples/lab/tiny.cnf
```

## How it works

Exhausting k distinct split variables yields up to two to the power of k subproblems. Their difficulty may vary widely.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&splitsat [-BENVTPIS num] [-pvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-B num` | the first CNF variable to use for splitting | 0 |
| `-E num` | the last CNF variable to use for splitting | 1000000000 |
| `-N num` | the number of CNF variables to use for splitting | 10 |
| `-V num` | the variable values to use (0, 1, or 2 for "any") | 2 |
| `-T num` | the runtime limit in seconds per subproblem | 5 |
| `-P num` | the number of concurrent processes | 1 |
| `-I num` | the max number of iterations (0 = infinity) | 1 |
| `-S num` | the random seed used to generate cofactors | 0 |
| `-p` | toggle using SatELIte (http://minisat.se/SatELite.html) | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L89) · [`Abc_CommandAbc9SplitSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1696)

Symbols in the handler · [`Cnf_SplitSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1698)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [Glossary](../glossary.md)
