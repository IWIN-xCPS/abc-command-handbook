# `satoko`

[简体中文](../../zh/commands/satoko.md)

Read a DIMACS file and invoke Satoko directly to check an existing CNF independently of the current network.

![DIMACS clause 2 0 → x₂ must be true → 1 -2 0 then forces x₁ · Substitute x₂ = 1 into x₁ ∨ ¬x₂. Only x₁ remains, so setting both variables to 1 satisfies the file.](../figures/satoko.svg)

## When to use

Use it to check whether the constraints in an existing DIMACS CNF file have a solution.

## Quick start

```abc
satoko examples/lab/tiny.cnf
```

Example output

```text
SATISFIABLE    Time =     0.00 sec
```

## How it works

The unit clause `2 0` forces variable 2 true. The clause `1 -2 0` then forces variable 1 true. Both clauses can hold together.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
satoko [-CPDEFGHIJKLMNOQRS num] [-hv]<file>.cnf
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | Help entry · limit on the number of conflicts | 0 |
| `-P num` | Help entry · limit on the number of propagations | 0 |
| `-D num` | Help entry · Constant value used by restart heuristics in forcing restarts | 0.800000 |
| `-E num` | Help entry · Constant value used by restart heuristics in blocking restarts | 1.400000 |
| `-F num` | Help entry · Lower bound n.of conflicts for start blocking restarts | 10000 |
| `-G num` | Help entry · Size of the moving avarege queue for LBD (force restart) | 50 |
| `-H num` | Help entry · Size of the moving avarege queue for Trail size (block restart) | 5000 |
| `-I num` | Help entry · N.of conflicts before first clause databese reduction | 2000 |
| `-J num` | Help entry · Increment to reduce | 300 |
| `-K num` | Help entry · Special increment to reduce | 1000 |
| `-L num` | Help entry · Protecs clauses from deletion for one turn if its LBD is lower | 30 |
| `-M num` | Help entry · Percentage of learned clauses to remove | 50 |
| `-N num` | Help entry · Max percentage of garbage in clause database | 30 |
| `-O num` | Help entry · Max clause size for binary resolution | 30 |
| `-Q num` | Help entry · Min clause LBD for binary resolution | 6 |
| `-R num` | Help entry · Clause activity decay factor (when using float clause activity) | 0.000000 |
| `-S num` | Help entry · Variable activity decay factor | 0.950000 |
| `-v` | Help entry · prints verbose information | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L82) · [`Abc_CommandSatoko`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L944)

Symbols in the handler · [`Cmd_DeriveOptionFromSettings`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L946)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [Glossary](../glossary.md)
