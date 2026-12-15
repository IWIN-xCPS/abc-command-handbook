# `dsat`

[简体中文](../../zh/commands/dsat.md)

Find a satisfying input for a single-output combinational AIG. For a difference circuit the model distinguishes the implementations.

![Target a∧b = 1 → SAT selects input 11 → Simulate to verify witness · Check a satisfying assignment by evaluating the circuit. For a two-input AND, only 11 makes the target high.](../figures/dsat.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
dsat
```

Example output

```text
SATISFIABLE    Time =     0.01 sec
```

## How it works

Only `11` activates a two-input AND, explaining `SATISFIABLE`. The single-output path simulates the resulting input to validate the model.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
dsat [-CILDE num] [-pansvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | limit on the number of conflicts | 0 |
| `-I num` | limit on the number of inspections | 0 |
| `-L num` | starting value for learned clause removal | 0 |
| `-D num` | delta value for learned clause removal | 0 |
| `-E num` | ratio percentage for learned clause removal | 0 |
| `-p` | align polarity of SAT variables | no |
| `-a` | toggle ANDing/ORing of miter outputs | ORing |
| `-n` | toggle using new solver | no |
| `-s` | enable silent computation (no reporting) | no |
| `-v` | prints verbose information | no |
| `-w` | Source · Toggle input pattern display | — |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L80) · [`Abc_CommandDSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L590)

Symbols in the handler · [`Abc_NtkDSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L608) · [`Cnf_DataSolveFromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L709) · [`Abc_NtkVerifySimulatePattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L722) · [`Abc_CexCreate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L726) · [`Abc_NtkMiterSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L760)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
