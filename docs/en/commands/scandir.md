# `scandir`

[简体中文](../../zh/commands/scandir.md)

Run this build's specialized directory scan.

![Directory → Select matching files → Load contents into memory](../figures/scandir.svg)

## When to use

It reads file contents. Use ls for a simple listing.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
scandir -D copies
```

## How it works

Matching file contents are read into memory. Limit the input directory and file set to bound the amount read.

Relative paths start at the working directory of the ABC process. The same script can therefore select different designs.

## Options

```text
scandir [-D string]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D str` | the directory to read files from | current |

## Pitfalls

Use a scratch directory. Back up target files and check which paths the command enumerates or changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L112) · [`CmdCommandScanDir`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1291)

Symbols in the handler · [`Extra_FileReadContents`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1369)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [Glossary](../glossary.md)
