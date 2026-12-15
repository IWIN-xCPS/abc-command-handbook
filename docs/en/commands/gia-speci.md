# `&speci`

[简体中文](../../zh/commands/gia-speci.md)

Use speculative reduction to check candidate equivalences. First run `&equiv -s` to attach candidate relations to the sequential graph.

![Candidates from &equiv -s → Reduce speculatively → Check assumed equalities](../figures/gia-speci.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&equiv`](gia-equiv.md)

## Quick start

The search stops early because too few candidates remain.

```abc
read examples/flows/bug.blif
strash
&get
&equiv -s
&speci
```

Example output

```text
Performing rounds of random simulation of 20 frames with 100 words.
Random simulation is stopped after 20 rounds.
pipeline : i/o =      1/      1  ff =      2  and =       1  lev =    1 (   0.33)  mem = 0.00 MB
cst =       0  cls =      0  lit =       0  unused =       4  proof =     0
Gia_CommandSpecI: No equivalences left.
```

## How it works

Replace class members temporarily with representatives and construct obligations for the proposed equalities. Here `cls = 0` and `No equivalences left` indicate that the candidates are exhausted and the command stops early. A separate property check is still needed.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&speci [-FC num] [-fmvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the max number of time frames | 100 |
| `-C num` | the max number of conflicts at a node | 25000 |
| `-f` | toggle starting BMC from a later frame | yes |
| `-m` | toggle miter vs. any circuit | miter |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L124) · [`Abc_CommandAbc9SpecI`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2146)

Symbols in the handler · [`Gia_CommandSpecI`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2148)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&equiv`](gia-equiv.md) · [Glossary](../glossary.md)
