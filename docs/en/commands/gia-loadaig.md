# `&loadaig`

[简体中文](../../zh/commands/gia-loadaig.md)

Restore a copy of the `&saveaig` snapshot over the current GIA to undo an experimental structural change.

![Snapshot from &saveaig → Copy stored AIG → Overwrite current GIA](../figures/gia-loadaig.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&saveaig`](gia-saveaig.md) → [`&b`](gia-b.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&saveaig
&b
&loadaig
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

The example saves the graph before balancing and restores `lev` to seven. Insert another `&ps` between `&b` and `&loadaig` to see the depth change that gets undone.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&loadaig [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L90) · [`Abc_CommandAbc9LoadAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1598)

Symbols in the handler · [`Gia_ManStopP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1618) · [`Gia_ManDupWithAttributes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1619) · [`Sn_ForgetGiaDescriptor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1621)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [`&saveaig`](gia-saveaig.md) · [`&b`](gia-b.md) · [Glossary](../glossary.md)
