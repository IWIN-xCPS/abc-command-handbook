# `&kissat`

[简体中文](../../zh/commands/gia-kissat.md)

The current GIA uses Kissat’s integrated API by default. A DIMACS filename instead selects the external Kissat executable.

![GIA or DIMACS file → Internal or external Kissat → Read the SAT verdict](../figures/gia-kissat.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&kissat
```

Example output

```text
CNF stats: Vars =      6. Clauses =       7. Literals =       13. Result: Satisfiable.  Time =     0.00 sec
```

## How it works

The two-input AND produces six CNF variables and seven clauses. The variable count includes internal signals introduced by encoding.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&kissat [-CT num] [-suckvh] [-A string] <file.cnf>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | limit on the number of conflicts | 0 |
| `-T num` | runtime limit in seconds | 0 |
| `-A num` | string containing additional command-line args for the Kissat binary | unused |
| `-s` | expect a satisfiable problem | no |
| `-u` | expect an unsatisfiable problem | no |
| `-c` | prints satisfying assignment if satisfiable | no |
| `-k` | calls Kissat through programmable APIs | yes |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L85) · [`Abc_CommandAbc9Kissat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1177)

Symbols in the handler · [`Mf_ManDumpCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1179) · [`Gia_ManKissatCall`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1180) · [`Abc_CommandAbc9Satoko`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1249) · [`Mf_ManGenerateCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1255) · [`Cnf_DataFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1262)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
