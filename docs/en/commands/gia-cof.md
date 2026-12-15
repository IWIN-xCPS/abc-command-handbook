# `&cof`

[简体中文](../../zh/commands/gia-cof.md)

Fix an input to a constant and inspect the function on the remaining variables. Input numbering starts at zero.

![Start with a ∧ b → Fix a = 1 with -V 0 -C 1 → Only b remains · The example fixes input 0, named a, to 1. In a ∧ b this leaves only b. Fixing a to 0 instead forces zero.](../figures/gia-cof.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&cof -V 0 -C 1
&ps
```

Example output

```text
Warning: Computing cofactor of var 0 with value 1.
pilot    : i/o =     10/      3  and =      19  lev =    6 (   4.67)  mem = 0.00 MB
```

## How it works

Fixing input 0 to 1 turns `a ∧ b` into `b`. The graph drops from 20 to 19 ANDs.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&cof [-VCLN num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-V num` | the zero-based ID of one variable to cofactor | 0 |
| `-C num` | cofactor one variable with a given constant (0 or 1) | unused |
| `-L num` | cofactor vars with fanout count higher than this | 0 |
| `-N num` | cofactoring the given number of last input variables | 0 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L157) · [`Abc_CommandAbc9Cof`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3808)

Symbols in the handler · [`Gia_ManComputeCofs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3810) · [`Gia_ManDupCofactorVar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3880) · [`Gia_ManDupCofAll`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3892) · [`Gia_ManDupCof`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3898)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
