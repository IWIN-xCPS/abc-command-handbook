# `&sat`

[简体中文](../../zh/commands/gia-sat.md)

Check whether each combinational GIA output can be asserted. Use this for a miter with multiple mismatch outputs.

![Two-input AND → Set both inputs high → Witness found · The two-input AND reaches 1 only on 11. This single witness is sufficient for a satisfiable verdict.](../figures/gia-sat.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&sat -v
```

Example output

```text
SAT solver statistics:
CO =        1  AND =        1  Conf =   100  MinVar =  2000  MinCalls =   200
Unsat calls      0  (  0.00 %)   Ave conf =      0.0   Time =     0.00 sec (  0.00 %)
Sat   calls      1  (100.00 %)   Ave conf =      0.0   Time =     0.00 sec (  0.00 %)
Undef calls      0  (  0.00 %)   Ave conf =      0.0   Time =     0.00 sec (  0.00 %)
Total time =     0.00 sec
```

## How it works

The sample shows one satisfiable call and no undefined calls. For multiple outputs, inspect the individual results too.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&sat [-JCRSN <num>] [-anmctxzvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-J num` | the SAT solver type | -1 |
| `-C num` | the max number of conflicts at a node | 100 |
| `-R num` | the max number of restarts at a node | 1 |
| `-S num` | the min number of variables to recycle the solver | 2000 |
| `-N num` | the min number of calls to recycle the solver | 200 |
| `-a` | toggle solving all outputs and saving counter-examples | no |
| `-n` | toggle using non-chronological backtracking | yes |
| `-m` | toggle miter vs. any circuit | circuit |
| `-t` | toggle using learning in curcuit-based solver | no |
| `-c` | toggle using circuit-based SAT solver | no |
| `-x` | toggle using new solver | no |
| `-y` | toggle using new solver | no |
| `-z` | toggle replacing proved cones by const0 | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L87) · [`Abc_CommandAbc9Sat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1462)

Symbols in the handler · [`Cbs2_ManSolveMiterNc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1464) · [`Cbs3_ManSolveMiterNc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1465) · [`Cec_ManSatSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1470) · [`Tas_ManSolveMiterNc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1576) · [`Cbs_ManSolveMiterNc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1578)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
