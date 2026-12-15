# `&topand`

[简体中文](../../zh/commands/gia-topand.md)

Decompose the top AND structure of a combinational miter to inspect smaller property components.

![Combinational miter → Decompose top-level AND → Inspect smaller terms](../figures/gia-topand.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
strash -i
&get
&topand
&ps
```

Example output

```text
Detected      5 AND leaves and      0 CI leaves.
Iter  1 : i/o =     10/      5  ff =      0  and =      18  lev =    7
The AIG cannot be decomposed using AND-decomposition.
Iter  2 : i/o =     10/      5  ff =      0  and =      18  lev =    7
pilot    : i/o =     10/      5  and =      18  lev =    7 (   4.20)  mem = 0.00 MB
```

## How it works

The example first identifies five AND leaves. The next pass finds no further split, leaving five outputs.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
&topand [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | yes |
| `-h` | print the command usage | — |

## Pitfalls

Check name and position matching. Implication rules out differences in only one direction. Equivalence requires both.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L156) · [`Abc_CommandAbc9Topand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3757)

Symbols in the handler · [`Gia_ManDupTopAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3785)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
