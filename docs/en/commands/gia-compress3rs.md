# `&compress3rs`

[简体中文](../../zh/commands/gia-compress3rs.md)

Compress the GIA by repeated rewriting with depth growth allowed. Compare both AND count and maximum level.

![Current GIA → Rewrite over several passes → Compare size and depth · On pilot, &compress2rs also gives 19 ANDs but one more level. Comparing area alone misses the difference.](../figures/gia-compress3rs.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&compress3rs
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      19  lev =    4 (   4.00)  mem = 0.00 MB
```

## How it works

Both this command and `&compress2rs` end at 19 ANDs on the example. The depths are 4 and 5 levels respectively.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&compress3rs [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L126) · [`Abc_CommandAbc9Compress3rs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2290)

Symbols in the handler · [`Gia_ManCompress3rs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2292)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
