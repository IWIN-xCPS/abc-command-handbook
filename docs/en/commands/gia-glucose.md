# `&glucose`

[简体中文](../../zh/commands/gia-glucose.md)

Solve DIMACS CNF with Glucose or use the current GIA when no file is given.

![DIMACS CNF or GIA → Run Glucose → Inspect SAT status · In tiny.cnf the unit clause fixes x₂. The second clause then forces x₁ high too.](../figures/gia-glucose.svg)

## When to use

Limit conflicts or request CNF output.

## Quick start

```abc
&glucose examples/lab/tiny.cnf
```

Example output

```text
c Simplification removed 0 variables and 0 clauses.  Time =     0.01 sec
SATISFIABLE      Time =     0.01 sec
```

## How it works

In `tiny.cnf` the unit clause `2 0` forces variable 2 true, so `1 -2 0` forces variable 1 true. Together these assignments explain `SATISFIABLE`.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&glucose [-C num] [-pdvh] <file.cnf>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | conflict limit | 0 |
| `-p` | enable preprocessing | 1 |
| `-d` | enable dumping CNF after proprocessing | 0 |
| `-v` | verbosity | 0 |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L60) · [`Abc_CommandGlucose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L78)

Symbols in the handler · [`Glucose_CreatePars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L119) · [`Glucose_SolveCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L123) · [`Glucose_SolveAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L133)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [Glossary](../glossary.md)
