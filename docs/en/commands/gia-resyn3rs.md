# `&resyn3rs`

[简体中文](../../zh/commands/gia-resyn3rs.md)

Interleave resubstitution with synthesis passes to replace new logic with existing signals. Compare node count and depth with `&resyn3`.

![Synthesis passes → Substitute existing signals → Compare ANDs and depth](../figures/gia-resyn3rs.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&resyn3rs
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      19  lev =    4 (   3.67)  mem = 0.00 MB
```

## How it works

The log progresses from `Resub6` to `Resub12` as the resubstitution cut size grows. Both this run and `&resyn3` finish at 19 ANDs and four levels, so the extra search saves neither metric here.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&resyn3rs [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L125) · [`Abc_CommandAbc9Resyn3rs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2243)

Symbols in the handler · [`Gia_ManCompress3rs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2245)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
