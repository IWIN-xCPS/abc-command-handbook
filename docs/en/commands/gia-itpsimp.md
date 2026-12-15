# `&itpsimp`

[简体中文](../../zh/commands/gia-itpsimp.md)

Simplify a plain AIG using conditions under which changes inside a fanout-free cone are unobservable. Remove extensions such as choices first.

![Fanout-free cone → Find unobservable changes → Simplify local logic · If x reaches an output only through x ∧ y, changing x cannot affect that output when y = 0.](../figures/gia-itpsimp.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&itpsimp -v
&ps
```

Example output

```text
&itpsimp: ANDs = 20 -> 20.  Time =     0.00 sec
pilot    : i/o =     10/      3  and =      20  lev =    4 (   3.67)  mem = 0.00 MB
```

## How it works

If x affects an output only through `x AND y`, x is free whenever y is zero. The example retains 20 ANDs while `&ps` shows depth falling from seven to four.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&itpsimp [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L138) · [`Abc_CommandAbc9ItpSimp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3016)

Symbols in the handler · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3036) · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3036) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3037) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3037) · [`Imc_ManRewriteOdc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3042)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
