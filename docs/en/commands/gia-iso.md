# `&iso`

[简体中文](../../zh/commands/gia-iso.md)

Compare sequential cones of influence, keep a representative per isomorphic output class and retain the grouping.

![Sequential output cones → Group isomorphic cones → Keep one per group](../figures/gia-iso.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&iso -v
&ps
```

Example output

```text
Reduced 3 outputs to 3 candidate   classes (0 outputs are in 0 non-trivial classes).  Time =     0.00 sec
Finished        0 outputs (out of        3)...Reduced 3 outputs to 3 equivalence classes (0 outputs are in 0 non-trivial classes).  Time =     0.00 sec
Nontrivial classes:
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

A nontrivial class contains at least two outputs. The three outputs here form three classes, so `Nontrivial classes` is empty and no output can be merged.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&iso [-neqdvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-n` | toggle using new fast algorithm | yes |
| `-e` | toggle computing lower bound on equivalence classes | no |
| `-q` | toggle improving quality at the expense of runtime | no |
| `-d` | toggle treating the current AIG as a dual-output miter | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing very verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L123) · [`Abc_CommandAbc9Iso`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3342)

Symbols in the handler · [`Gia_ManIsoReduce2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3388) · [`Gia_ManIsoReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3390)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
