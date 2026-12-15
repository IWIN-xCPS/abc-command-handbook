# `&isonpn`

[简体中文](../../zh/commands/gia-isonpn.md)

Group combinational outputs by functional isomorphism under input negation, permutation and output negation. Polarity can differ within a class.

![Output functions → Permute and negate inputs → Group up to output negation · Negating both inputs and the output changes AND into OR. This is equivalence under phase changes only.](../figures/gia-isonpn.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&isonpn -v
&ps
```

Example output

```text
Nontrivial classes:
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

For example, complementing both inputs and the output turns a two-input AND into OR. Such a match allows signal transformations and does not justify wiring the original outputs together.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&isonpn [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L124) · [`Abc_CommandAbc9IsoNpn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3428)

Symbols in the handler · [`Gia_ManIsoNpnReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3430)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
