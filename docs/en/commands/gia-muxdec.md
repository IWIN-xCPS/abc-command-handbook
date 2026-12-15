# `&muxdec`

[简体中文](../../zh/commands/gia-muxdec.md)

Restructure functions into six-variable cofactors and mux trees. The command accepts 7 to 26 combinational inputs and truth-table cost grows quickly with width.

![7 to 26 inputs → Form six-variable cofactors → Select through a mux tree · Each assignment of four select bits leaves a function of six variables. A mux selects among at most 16 such functions.](../figures/gia-muxdec.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&muxdec
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      58  lev =   10 (   9.67)  mem = 0.00 MB
```

## How it works

With ten inputs, reserving six for data leaves four to select up to 16 cofactors. The selection tree costs logic too, and the example grows from 20 ANDs to 58.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&muxdec [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L151) · [`Abc_CommandAbc9MuxDec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3432)

Symbols in the handler · [`Gia_ManPerformMuxDec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3434) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3456)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
