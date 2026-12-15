# `&cfraig`

[简体中文](../../zh/commands/gia-cfraig.md)

Sweep with SAT under the allowed inputs. The final outputs encode constraints that hold when zero.

![Constraint outputs = 0 → SAT sweep legal inputs → Merge proven equivalents · Under a one-hot assumption no pair can be high together. A reduction using that fact may fail on unrestricted inputs.](../figures/gia-cfraig.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&add1hot`](gia-add1hot.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&add1hot
&cfraig
&ps
```

Example output

```text
Warning: Appending 1-hotness constraints to the PIs.
pilot    : i/o =     10/      3  and =       2  lev =    2 (   0.67)  mem = 0.00 MB
```

## How it works

One-hot constraints on primary inputs leave just two ANDs here. This result depends on the one-hot assumption and does not extend to arbitrary inputs.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&cfraig [-WC <num>] [-acvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of simulation words | 1 |
| `-C num` | the max number of conflicts at a node | 1000 |
| `-a` | toggle appending constraints to the result | no |
| `-c` | toggle performing internal verification | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L131) · [`Abc_CommandAbc9CFraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3174)

Symbols in the handler · [`Ssc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3179) · [`Ssc_PerformSweepingConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3225)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&add1hot`](gia-add1hot.md) · [Glossary](../glossary.md)
