# `%read`

[简体中文](../../zh/commands/word-read.md)

Read a supported Verilog, SMT or NDR design into the word-level workspace and retain operations and widths for analysis.

![Verilog, SMT or NDR → Keep operators and widths → Word-level workspace](../figures/word-read.svg)

## When to use

Use it to keep operations such as addition and multiplication visible for word-level analysis.

## Quick start

```abc
%read examples/flows/and.v
%ps
```

Example output

```text
gate2                : PI =    2  PO =    1  FF =    0  Obj =      0  Mem = 0.003 MB
```

## How it works

The input type selects a reader that builds word-level objects. The example checks the two-input, one-output interface with `%ps`.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%read [-opivh] <file_name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-o` | toggle using old SMT-LIB parser | no |
| `-p` | toggle printing parse SMT-LIB tree | no |
| `-i` | toggle reading interface only | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L81) · [`Abc_CommandReadWlc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L152)

Symbols in the handler · [`Wlc_TransferPioNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L154) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L195) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L203) · [`Wlc_ReadVer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L205) · [`Wlc_ReadSmt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L210)

[`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
