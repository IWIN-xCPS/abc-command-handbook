# `&catbtor`

[简体中文](../../zh/commands/gia-catbtor.md)

Parse and print a BTOR file to inspect expressions and node references before importing the model.

![BTOR text → Parse node references → Inspect expressions](../figures/gia-catbtor.svg)

## When to use

Inspect the parsed list if a BTOR file appears to reference the wrong node.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&catbtor controller.btor
```

## How it works

The handler returns the parser status directly. The printed node listing lets you inspect the file while leaving the current GIA in place.

Relative paths start at the working directory of the ABC process. The same script can therefore select different designs.

## Options

```text
&catbtor [-v] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | — |

## Pitfalls

Use a scratch directory. Back up target files and check which paths the command enumerates or changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L103) · [`Abc_CommandAbc9CatBtor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L2065)

Symbols in the handler · [`Abc_BtorCat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L2066)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [Glossary](../glossary.md)
