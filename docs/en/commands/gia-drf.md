# `&drf`

[简体中文](../../zh/commands/gia-drf.md)

Run one refactoring pass on a plain GIA and cache reusable factorizations. Level preservation starts enabled.

![Local AND cone → Factor and reuse results → Depth-limited replacement](../figures/gia-drf.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&drf -v
&ps
```

Example output

```text
&drf: ANDs 20 -> 20. Rewrites = 0. Merges = 0. Cuts = 8. Limited = 0.
&drf: shape-cache hits 0  resident 0.
&drf: factor-cache hits 0  resident 8. Clears = 0.
&drf: import 0.001000  cuts 0.000000  evaluate 0.000000  update 0.000000  export 0.000000  total 0.001000 sec
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

In `factor-cache`, `resident 8` means eight stored entries and `hits 0` means no reuse this round. `Rewrites` counts actual rewrites and is also zero here.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&drf [-lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | toggle preserving the number of levels | yes |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L139) · [`Abc_CommandAbc9Drf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3124)

Symbols in the handler · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3144) · [`Gia_ManMuxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3144) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3144) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3144) · [`Drf_ManRefactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3149)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
