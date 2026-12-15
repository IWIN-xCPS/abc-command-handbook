# `&dfs`

[简体中文](../../zh/commands/gia-dfs.md)

Reorder graph objects by depth-first traversal. Preserve any records keyed by old node IDs before reordering.

![Existing node IDs → Depth-first traversal → Renumbered graph](../figures/gia-dfs.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&dfs
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

The example keeps 20 ANDs and 7 levels. The fanin visited first affects node order while each AND retains both operands.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&dfs [-ncfolvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-n` | toggle using normalized ordering | no |
| `-c` | toggle using ordering for AIG with choices | no |
| `-f` | toggle using reverse fanin traversal order | no |
| `-o` | toggle using reverse output traversal order | no |
| `-l` | toggle using levelized order | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L160) · [`Abc_CommandAbc9Dfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4128)

Symbols in the handler · [`Gia_ManDupChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4130) · [`Gia_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4174) · [`Gia_ManDupLevelized`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4176) · [`Gia_ManDupOrderAiger`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4178) · [`Gia_ManDupOrderDfsReverse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4180)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
