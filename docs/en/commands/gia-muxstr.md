# `&muxstr`

[简体中文](../../zh/commands/gia-muxstr.md)

Group cofactors on inputs shared by several outputs and rebuild selection logic when the groups allow a smaller control encoding. Without a useful grouping the command can report a failed transformation.

![Shared control inputs → Group related cofactors → Recode if simpler](../figures/gia-muxstr.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read shared_selects.aig
&muxstr
```

## How it works

If four control combinations select only two distinct data functions, one bit can encode the choice. When every combination selects a different function, this particular compression has no room to help.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&muxstr [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L150) · [`Abc_CommandAbc9MuxStr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3280)

Symbols in the handler · [`Gia_ManCofStructure`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3282)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
