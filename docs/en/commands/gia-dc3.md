# `&dc3`

[简体中文](../../zh/commands/gia-dc3.md)

Coordinate area optimization passes on a plain GIA. Convert graphs with choices, explicit XOR or MUX nodes, or barrier buffers first.

![Plain AND graph → Coordinate area reductions → Measure remaining ANDs · On pilot the first pair counts ANDs. The second counts levels. A gain in one does not guarantee a gain in the other.](../figures/gia-dc3.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&dc3
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      19  lev =    4 (   3.67)  mem = 0.00 MB
```

## How it works

The example goes from 20 ANDs and 7 levels to 19 ANDs and 4 levels. Read `lev` for the longest path and `and` for logic size.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&dc3 [-lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | toggle preserving the number of levels | yes |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L128) · [`Abc_CommandAbc9Dc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2337)

Symbols in the handler · [`Gia_ManDc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2339) · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2358) · [`Gia_ManMuxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2358) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2359) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2359)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
