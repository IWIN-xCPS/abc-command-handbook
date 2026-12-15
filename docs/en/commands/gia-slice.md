# `&slice`

[简体中文](../../zh/commands/gia-slice.md)

Slice off the input-side region of a graph by support size to isolate logic that depends on few inputs.

![Input-side logic → Limit support set size → Extract low-support region](../figures/gia-slice.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&slice -S 4
&ps
```

Example output

```text
pilot    : i/o =     10/      4  and =      13  lev =    4 (   3.25)  mem = 0.00 MB
```

## How it works

The slice boundary supplies new outputs. This example goes from three to four outputs, so direct interface comparison is inappropriate.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&slice [-S num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | the largest support size to keep in the slide | 6 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L166) · [`Abc_CommandAbc9Slice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4695)

Symbols in the handler · [`Gia_ManDupSliced`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4729)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
