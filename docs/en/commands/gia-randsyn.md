# `&randsyn`

[简体中文](../../zh/commands/gia-randsyn.md)

Generate an alternative synthesis structure from a seed. Hold the mapper and target width fixed to isolate its effect on mapping.

![Fixed seed → Vary synthesis structure → Compare under one mapper](../figures/gia-randsyn.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&randsyn -S 3
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
```

## How it works

Seed 3 reduces the example from seven levels to five while keeping 20 ANDs. Reload the original graph before changing the seed so the previous restructuring cannot affect the comparison.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&randsyn [-S <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S <num>` | user-specified random seed (0 <= num <= 100) | 0 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L150) · [`Abc_CommandAbc9RandSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5069)

Symbols in the handler · [`Gia_ManRandSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5071) · [`Abc_Random`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5104)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
