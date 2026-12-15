# `psat`

[简体中文](../../zh/commands/psat.md)

Solve a combinational AIG using partitions to explore the effect of partition size on SAT solving.

![Combinational AIG → Split by partition size → Solve partitioned SAT](../figures/psat.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
psat
```

Example output

```text
Partitioning derived 1 partitions. Time =     0.00 sec
Partions were transformed into AIGs. Time =     0.00 sec
   0 : Aig =      1. Vs =       6. RootCs =       5. LearnCs =      0. Time =     0.02 sec
SATISFIABLE    Time =     0.02 sec
```

## How it works

The example generates a single partition, avoiding cross-partition coordination. To study partitioning effects, vary `-P` on a larger circuit.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
psat [-APC num] [-psvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A num` | partitioning algorithm | 0 |
| `-P num` | limit on the partition size | 10000 |
| `-C num` | limit on the number of conflicts | 1000000 |
| `-p` | align polarity of SAT variables | yes |
| `-s` | apply logic synthesis to each partition | no |
| `-v` | prints verbose information | yes |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L86) · [`Abc_CommandPSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1305)

Symbols in the handler · [`Abc_NtkPartitionedSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1319) · [`Abc_NtkVerifySimulatePattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1405) · [`Abc_NtkMiterSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1407)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
