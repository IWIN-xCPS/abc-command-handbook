# `&isost`

[简体中文](../../zh/commands/gia-isost.md)

Use the structural hashing path to reduce isomorphic combinational output cones. Compare the grouping with `&isonpn`.

![Combinational output cones → Hash matching structures → Remove duplicate cones](../figures/gia-isost.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&isost -v
&ps
```

Example output

```text
Support computation =     0.00 sec
Nontrivial classes:
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

Two logic trees differing only in variable names are candidates for structural matching. Separate groups can still implement the same function through different structures.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&isost [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L125) · [`Abc_CommandAbc9IsoSt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3495)

Symbols in the handler · [`Gia_ManIsoStrashReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3497)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
