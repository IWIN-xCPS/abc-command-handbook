# `&satenum`

[简体中文](../../zh/commands/gia-satenum.md)

Enumerate solutions of a combinational miter. Budget time or conflicts for functions with many satisfying assignments.

![Require a ∧ b = 1 → Only assignment 11 works → Block 11 and try again · Block 11 with ¬a ∨ ¬b. The AND can no longer be true, so enumeration ends after one assignment.](../figures/gia-satenum.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&satenum
```

Example output

```text
Enumerated the complete set of 1 assignments.  Time =     0.00 sec
```

## How it works

Each found assignment must be excluded before continuing. Two-input AND has just one satisfying assignment with both bits high.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&satenum [-CT <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the max number of conflicts at a node | 0 |
| `-T num` | global timeout | 0 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L88) · [`Abc_CommandAbc9SatEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1629)

Symbols in the handler · [`Gia_ManSatEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1631)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
