# `&anorm`

[简体中文](../../zh/commands/gia-anorm.md)

Normalize recognized adder trees before arithmetic comparison. If recognition fails, the resulting graph is a copy of the input.

![Arithmetic GIA → Identify adder trees → Normalize matching regions · The adder has eight weight ranks. Normalizing it saves 16 ANDs at the same depth in this run.](../figures/gia-anorm.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&anorm
&ps
```

Example output

```text
Processing tree 0:  Ranks = 8.  Adders = 8.  Leaves = 17.  Roots = 9.
adder8   : i/o =     17/      9  and =      56  lev =   18 (  11.78)  mem = 0.00 MB
```

## How it works

The adder reports eight weight ranks and eight adders. Normalization takes 72 ANDs to 56 while maximum depth stays at 18.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&anorm [-bvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggles working with Booth multipliers | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L79) · [`Abc_CommandAbc9Anorm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L508)

Symbols in the handler · [`Acec_Normalize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L534)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
