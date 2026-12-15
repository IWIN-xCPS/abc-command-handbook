# `&esop`

[简体中文](../../zh/commands/gia-esop.md)

Express outputs as XORs of product terms to inspect parity-oriented logic.

![Repeated product terms → Two copies cancel → The remaining term · XOR cancels a repeated product. Ordinary OR would keep one copy of ab.](../figures/gia-esop.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&esop
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      34  lev =    8 (   6.67)  mem = 0.00 MB
```

## How it works

A repeated term cancels in XOR, as in `ab ⊕ ab ⊕ c = c`. The example rebuilds to 34 ANDs, so a concise XOR expression need not yield a small AIG.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&esop [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L168) · [`Abc_CommandAbc9Esop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4981)

Symbols in the handler · [`Eso_ManCompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4983)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
