# `&fadds`

[简体中文](../../zh/commands/gia-fadds.md)

Recognize full-adder chains and represent them as white boxes so later passes can preserve carry structure.

![Sum and carry logic → Find full-adder chains → Preserve chains as boxes · Select -n for natural chains or -a to construct them. With both off the sample retains 72 ANDs.](../figures/gia-fadds.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&fadds
&ps
```

Example output

```text
adder8   : i/o =     17/      9  and =      72  lev =   18 (  11.78)  mem = 0.00 MB
```

## How it works

Natural detection `-n` and artificial chain construction `-a` both start off, so the example copies the graph at 72 ANDs and 18 levels. Use `-n` to detect existing chains.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&fadds [-NBSLP num] [-nafxvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | minimum length of a natural full-adder chain to detect | 3 |
| `-B num` | full-adder box delay (percentage of AND-gate delay) | 0 |
| `-S num` | minimum length of an artificial full-adder chain | 3 |
| `-L num` | maximum length of an artificial full-adder chain | 32 |
| `-P num` | maximum number of artificial full-adder chains to detect | 50 |
| `-n` | toggles detecting natural full-adder chains | no |
| `-a` | toggles detecting artificial full-adder chains | no |
| `-f` | toggles allowing external fanouts in artificial chains | no |
| `-x` | toggles using XOR to generate fanouts in artificial chains | no |
| `-b` | toggles ignoring boxes when computing delays | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L75) · [`Abc_CommandAbc9Fadds`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L200)

Symbols in the handler · [`Gia_ManDupWithNaturalBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L202) · [`Gia_ManDupWithArtificialBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L203) · [`Gia_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L300) · [`Gia_ManTransferTiming`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L301)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
