# `&qbf`

[简体中文](../../zh/commands/gia-qbf.md)

Find parameter values that force one combinational output high for every assignment of the remaining inputs. The first P primary inputs are parameters.

![Require p ∧ x = 1 → Test x = 0 → No universal choice of p · The assignment x = 0 makes the output zero for both parameter values. Neither choice of p works for every x.](../figures/gia-qbf.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&qbf -P 1
```

Example output

```text
The problem is UNSAT after 0 iterations.  Time =     0.00 sec
```

## How it works

The example asks for a parameter p making `p AND x` true for every x. Choosing x = 0 rules out every p, which explains `UNSAT`.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&qbf [-PICTK num] [-degcsvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | number of parameters p (should be the first PIs) | -1 |
| `-I num` | quit after the given iteration even if unsolved | 0 |
| `-C num` | conflict limit per problem | 0 |
| `-T num` | global timeout | 0 |
| `-K num` | the number of input bits (for encoding miters only) | 0 |
| `-d` | toggle dumping QDIMACS file instead of solving (complemented QBF) | no |
| `-e` | toggle dumping QDIMACS file instead of solving (original QBF) | no |
| `-g` | toggle using Glucose 3.0 by Gilles Audemard and Laurent Simon | no |
| `-c` | toggle using CaDiCaL by Armin Biere | no |
| `-s` | no printout except when a solution is found | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L91) · [`Abc_CommandAbc9Qbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1902)

Symbols in the handler · [`Gia_QbfDumpFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1904) · [`Gia_QbfDumpFileInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1905) · [`Gia_QbfSolve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1906)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
