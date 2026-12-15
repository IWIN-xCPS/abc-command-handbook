# `%gen`

[简体中文](../../zh/commands/word-gen.md)

Generate a test design from mini-Verilog.

![Mini-Verilog string → Parse expression → Test design](../figures/word-gen.svg)

## When to use

For compound expressions, export with -F and use a full Verilog front end.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%gen "mtest;i4a,b;o4z=a*b"
```

## How it works

The word-level Verilog reader parses the string. Inspect ports and operators on the result with `%ps`.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%gen [-F file] [-svh] "<mini_verilog_string>"
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F file` | optional file name to save the design in standard Verilog | unused |
| `-s` | prints Verilog using a shorter format | yes |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L83) · [`Abc_CommandGenWlc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L322)

Symbols in the handler · [`Wlc_ReadVer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L379) · [`Wlc_AbcUpdateNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L381)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
