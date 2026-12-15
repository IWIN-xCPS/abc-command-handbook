# `&decla`

[简体中文](../../zh/commands/gia-decla.md)

Recognize and remove carry-lookahead structures to simplify subsequent analysis of arithmetic logic as adder trees.

![Adder logic → Remove carry lookahead → Inspect the adder tree](../figures/gia-decla.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&decla
&ps
```

Example output

```text
Processing tree 0:  Ranks = 8.  Adders = 8.  Leaves = 17.  Roots = 9.
Added 0 adders for replace CLAs.  Time =     0.00 sec
adder8   : i/o =     17/      9  and =      72  lev =   18 (  11.78)  mem = 0.00 MB
```

## How it works

`Adders = 8` counts recognized adders and `Added 0 adders` counts new ones introduced for replacement. The example’s carry chain needs no extra cells.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&decla [-bvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggles working with Booth multipliers | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L80) · [`Abc_CommandAbc9Decla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L558)

Symbols in the handler · [`Acec_ManDecla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L584)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
