# `bb2wb`

[简体中文](../../zh/commands/bb2wb.md)

Replace black boxes with AND-based white boxes for connectivity experiments.

![Black box → Model with AND logic → Visible test implementation](../figures/bb2wb.svg)

## When to use

Placeholder logic does not guarantee the original module behavior.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
bb2wb blocks.blif placeholder.blif
```

## How it works

Both operands are filenames. For a two-input box the replacement gives 0 on `01`. Check the specification separately for the original box.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
bb2wb [-svh] <file_in> <file_out>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | toggle using sequential white boxes | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L142) · [`Abc_CommandBb2Wb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2675)

Symbols in the handler · [`Abc_NtkConvertBb2Wb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2677)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [Glossary](../glossary.md)
