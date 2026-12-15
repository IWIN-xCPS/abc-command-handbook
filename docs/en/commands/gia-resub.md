# `&resub`

[简体中文](../../zh/commands/gia-resub.md)

Run one pass looking for existing signals that can replace local logic. Limit new nodes while preserving levels by default.

![Target uses a product → Reuse nearby u = ab → Drive XOR with u · If u = ab already exists, a candidate needs just one XOR with c. Check the cost in the actual graph representation.](../figures/gia-resub.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&resub
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

The setting `-N 0` still permits reuse. If an internal node already computes the target function, reconnecting to it can eliminate the entire duplicate implementation.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&resub [-KNM num] [-flvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | maximum cut size (4 to 16) | 8 |
| `-N num` | maximum new nodes (0 to 4) | 1 |
| `-M num` | minimum nodes saved | 1 |
| `-f` | toggle faster search with reduced effort | no |
| `-l` | toggle preserving the number of levels | yes |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L78) · [`Abc_CommandAbc9Resub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1147)

Symbols in the handler · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1183) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1183) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1183) · [`Gia_ManIsSeqWithBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1188) · [`Gia_ManIsNormalized`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1188)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
