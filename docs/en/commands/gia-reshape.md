# `&reshape`

[简体中文](../../zh/commands/gia-reshape.md)

Try to reorganize logic by reusing existing signals through resubstitution.

## When to use

For a related task, see [`resub`](resub.md).

## Quick start

This entry cannot currently perform the operation.

## How it works

Switching `-a` selects the other stub. The graph updater reports `Transformation has failed` on a null result and keeps the current graph available for `&resub`.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggles selecting the algorithm | no |
| `-s` | toggles using simple method | no |
| `-v` | toggles printing verbose information | no |
| `-w` | toggles printing additional information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L132) · [`Abc_CommandAbc9Reshape`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2707)

Symbols in the handler · [`Gia_ManReshape1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2709) · [`Gia_ManReshape2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2710) · [`Abc_CommandAbc9Resub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2741)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [Glossary](../glossary.md)
