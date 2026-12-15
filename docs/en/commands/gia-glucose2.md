# `&glucose2`

[简体中文](../../zh/commands/gia-glucose2.md)

Use the second Glucose interface on CNF or the current GIA.

![Clauses or current graph → Second Glucose interface → Read solver verdict](../figures/gia-glucose2.svg)

## When to use

Toggle preprocessing to compare against `&glucose`.

## Quick start

```abc
&glucose2 examples/lab/tiny.cnf
```

Example output

```text
c Simplification removed 0 variables and 0 clauses.  Time =     0.00 sec
SATISFIABLE      Time =     0.00 sec
```

## How it works

`Simplification removed 0 variables and 0 clauses` reports that preprocessing removed neither variables nor clauses. The later `SATISFIABLE` line gives the result.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&glucose2 [-C num] [-pvh] <file.cnf>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | conflict limit | 0 |
| `-p` | enable preprocessing | 1 |
| `-v` | verbosity | 0 |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L60) · [`Abc_CommandGlucose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L78)

Symbols in the handler · [`Glucose_CreatePars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L115) · [`Glucose2_SolveCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L119) · [`Glucose2_SolveAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L129)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [Glossary](../glossary.md)
