# `isat`

[简体中文](../../zh/commands/isat.md)

Use Ivy to try proving a miter constantly zero. A conflict budget limits the search for an asserted mismatch.

![Miter output m → Ivy tests m = 1 → UNSAT proves m ≡ 0 · The miter asks whether any paired output can differ. Only UNSAT rules out every possible mismatch.](../figures/isat.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`balance`](balance.md) → [`miter`](miter.md)

## Quick start

```abc
read examples/pilot.blif
strash
balance
miter examples/pilot.blif
isat -v
```

Example output

```text
SimWords = 0. Rounds = 0. Mem = 0.00 MB.  Classes: Beg = 0. End = 0.
Proof = 1. Counter-example = 0. Fail = 0. FailReal = 0. Zero = 0.
Final = 0. Miter = 0. Total = 32. Mux = 0. (Exor = 0.) SatVars = 24.
…
Class refining   =     0.00 sec
TOTAL RUNTIME    =     0.00 sec
```

## How it works

The example compares a balanced network with its original file. `Proof = 1`, `Counter-example = 0` and `Fail = 0` report one successful proof with no counterexample or inconclusive check.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
isat [-C num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | limit on the number of conflicts | 100000 |
| `-l` | Source · Toggle level updates | — |
| `-z` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L77) · [`Abc_CommandISat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L202)

Symbols in the handler · [`Abc_NtkIvySat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L208)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`balance`](balance.md) · [Glossary](../glossary.md)
