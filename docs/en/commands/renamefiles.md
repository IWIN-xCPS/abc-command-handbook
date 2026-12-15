# `renamefiles`

[简体中文](../../zh/commands/renamefiles.md)

Rename files on disk in a selected directory.

![Directory contents → Filter by extension → Renamed files on disk](../figures/renamefiles.svg)

## When to use

Work in a disposable copy and check the extension filter first.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
renamefiles -D copies -E blif -N case
```

## How it works

The batch determines numbering and digit widths. Check ordering and name collisions on copies.

Relative paths start at the working directory of the ABC process. The same script can therefore select different designs.

## Options

```text
renamefiles [-DEN str] [-B num]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D str` | the directory to read files from | current |
| `-E str` | the extension of files to look for | none |
| `-N str` | the root of the resulting files | none |
| `-B num` | the base number for all files | 0 |

## Pitfalls

Use a scratch directory. Back up target files and check which paths the command enumerates or changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L113) · [`CmdCommandRenameFiles`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1486)

Symbols in the handler · [`Abc_QuickSortCost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1596) · [`Abc_Base10Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1599)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [Glossary](../glossary.md)
