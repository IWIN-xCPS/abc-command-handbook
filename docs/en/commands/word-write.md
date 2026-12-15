# `%write`

[简体中文](../../zh/commands/word-write.md)

Export the word-level design. A .ndr suffix selects the NDR writer. Other names take the Verilog path.

![Word network → Check filename suffix → .ndr → NDR, else Verilog](../figures/word-write.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

```abc
%read examples/flows/and.v
%write copy.v
```

Output files · `copy.v`

## How it works

The example writes `copy.v`. Load it with `%read` to compare port widths and operations.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%write [-anfvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle adding a CO for each node | no |
| `-n` | toggle splitting into individual nodes | no |
| `-f` | toggle skipping flops when writing file | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L82) · [`Abc_CommandWriteWlc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L242)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L244) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L279) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L287) · [`Wlc_WriteNdr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L288) · [`Wlc_NtkDupSingleNodes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L291)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
