# `&undo`

[简体中文](../../zh/commands/gia-undo.md)

Reverse the previous GIA transformation. Use undo for the ordinary network's history.

![Previous GIA → Apply a graph transformation → Undo in GIA only](../figures/gia-undo.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&b`](gia-b.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&b
&undo
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

Compare depth with `&ps` around rollback. The restored GIA here has 20 ANDs and seven levels.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&undo [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L102) · [`Abc_CommandAbc9Undo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L2015)

Symbols in the handler · [`Sn_ForgetGiaDescriptor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L2043)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [`&b`](gia-b.md) · [Glossary](../glossary.md)
