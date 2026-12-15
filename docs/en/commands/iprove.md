# `iprove`

[简体中文](../../zh/commands/iprove.md)

Combine rewriting and SAT on a combinational miter. If the output encodes an implication violation, unsatisfiability proves the implication.

![Test a∧b ⇒ a∨b → Seek (a∧b) ∧ ¬(a∨b) → UNSAT proves implication](../figures/iprove.svg)

## When to use

Before running the example · [`miter`](miter.md)

## Quick start

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
iprove
```

Example output

```text
UNSATISFIABLE  Time =     0.01 sec
```

## How it works

The two sides compute `a ∧ b` and `a ∨ b`. Violating the implication would require both `a` and `¬a`, explaining the UNSAT result.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
iprove [-NCFGMI num] [-L file] [-rfbvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | max number of iterations | 6 |
| `-C num` | max starting number of conflicts in mitering | 5000 |
| `-F num` | max starting number of conflicts in fraiging | 2 |
| `-G num` | multiplicative coefficient for fraiging | 8 |
| `-M num` | max last-gasp number of conflicts in mitering | 0 |
| `-I num` | max number of clause inspections in all SAT calls | 0 |
| `-L file` | the log file name | no logging |
| `-r` | toggle the use of rewriting | yes |
| `-f` | toggle the use of FRAIGing | yes |
| `-b` | toggle the use of BDDs | no |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L111) · [`Abc_CommandIProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L619)

Symbols in the handler · [`Abc_NtkIvyProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L627) · [`Prove_ParamsSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L631) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L747) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L749) · [`Abc_NtkVerifySimulatePattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L758)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
