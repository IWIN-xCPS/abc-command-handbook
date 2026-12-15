# `&syn4`

[简体中文](../../zh/commands/gia-syn4.md)

Invoke the fourth AIG synthesis path. Compare both graph size and a fixed-K mapping against &syn3.

![Fourth synthesis engine → Compare with &syn3 → Trade area for depth · Compared with &syn3 on pilot, one extra AND saves one level. Choose according to the depth budget.](../figures/gia-syn4.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&syn4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      21  lev =    4 (   3.67)  mem = 0.00 MB
```

## How it works

This yields 21 ANDs in four levels. Relative to the third flow, one extra node saves a level.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&syn4 [-vwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing additional information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L135) · [`Abc_CommandAbc9Syn4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2917)

Symbols in the handler · [`Gia_ManAigSyn4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2944)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
