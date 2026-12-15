# `&qvar`

[简体中文](../../zh/commands/gia-qvar.md)

Keep the first P inputs as parameters and cofactor the rest. OR the cofactors for existential quantification or AND them for universal quantification.

![Keep parameter p → Fix x each way → Combine the cofactors · OR the two cofactors for existential quantification. AND them for universal quantification.](../figures/gia-qvar.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&qvar -P 1 -e
&print_truth
```

Example output

```text
Output        0 : 0xA
```

## How it works

Eliminating x from `p AND x` gives cofactors 0 and p. The `-e` option ORs them to get p, so the four bits of `0xA` alternate with the first input alone.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&qvar [-P num] [-uevh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | number of parameters p (should be the first PIs) | -1 |
| `-u` | toggle ANDing cofactors (universal quantification) | no |
| `-e` | toggle ORing cofactors (existential quantification) | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Specify polarity and quantifiers. UNSAT applies to the encoded formula, and a timeout leaves the query open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L165) · [`Abc_CommandAbc9QVar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4740)

Symbols in the handler · [`Gia_QbfQuantifyAll`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4742)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
