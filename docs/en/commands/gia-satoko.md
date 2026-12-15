# `&satoko`

[简体中文](../../zh/commands/gia-satoko.md)

Check GIA outputs with Satoko or supply a DIMACS file directly. Split the query to identify satisfiable outputs.

![Multi-output GIA → -i splits the query → Incremental Satoko checks](../figures/gia-satoko.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&satoko -s
```

Example output

```text
Output      0 : SATISFIABLE    Time =     0.00 sec
Output      1 : SATISFIABLE    Time =     0.00 sec
Output      2 : SATISFIABLE    Time =     0.00 sec
Total time =     0.00 sec
```

## How it works

Reports from `Output 0` through `Output 2` follow graph output order. Use `-i` to split a multi-output query and solve incrementally.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&satoko [-C num] [-sivh] <file.cnf>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | limit on the number of conflicts | 0 |
| `-s` | split multi-output miter into individual outputs | no |
| `-i` | split multi-output miter and solve incrementally | no |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L83) · [`Abc_CommandAbc9Satoko`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1033)

Symbols in the handler · [`Gia_ManSatokoDimacs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1035) · [`Gia_ManSatokoCall`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1036)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
