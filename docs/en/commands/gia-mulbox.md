# `&mulbox`

[简体中文](../../zh/commands/gia-mulbox.md)

Extract multiplier and register white boxes from an unmapped AIG and write a unit-delay box library to the named output.

![Unmapped AIG → Box multipliers and registers → Write unit-delay library](../figures/gia-mulbox.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read multiplier.aig
&mulbox multiplier.box
```

## How it works

A white box retains a module boundary while exposing its function to the tool. Use `-v` to check product widths and counts, particularly in designs that truncate products.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&mulbox [-vh] <boxlib>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing product widths and counts | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L152) · [`Abc_CommandAbc9MulBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3321)

Symbols in the handler · [`Gia_ManMulBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3335)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
