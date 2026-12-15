# `&sopb`

[简体中文](../../zh/commands/gia-sopb.md)

Balance logic paths using sums of products. Inspect depth around local two-level expressions.

![Sum of products → Factor and balance terms → Inspect local depth](../figures/gia-sopb.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&sopb
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    4 (   4.00)  mem = 0.00 MB
```

## How it works

Balancing the ANDs within products and the OR across terms can shorten paths. This yields 20 ANDs and four levels.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&sopb [-LWCR num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L num` | optimize paths above this level | 0 |
| `-W num` | optimize paths falling into this window | 0 |
| `-C num` | the number of cuts at a node | 8 |
| `-R num` | the delay relaxation ratio (num >= 0) | 0 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L161) · [`Abc_CommandAbc9Sopb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4353)

Symbols in the handler · [`Gia_ManPerformSopBalanceWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4425) · [`Gia_ManPerformSopBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4427)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
