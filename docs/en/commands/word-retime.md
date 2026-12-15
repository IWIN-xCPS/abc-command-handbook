# `%retime`

[简体中文](../../zh/commands/word-retime.md)

Try relocating register boundaries in an NDR design.

![NDR data path → Try moving registers → New boundary if feasible](../figures/word-retime.svg)

## When to use

Use the same treatment of I/O delays when comparing paths.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%retime design.ndr
```

## How it works

The pass evaluates register movement across word-level boundaries. Keep operator widths and delay models consistent.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%retime [-isdvh] [file.ndr]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-i` | toggle ignoring delays of IO paths | no |
| `-s` | toggle skipping simple nodes in recorded moves | no |
| `-d` | toggle dumping the network in Verilog | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L94) · [`Abc_CommandRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1496)

Symbols in the handler · [`Wln_NtkRetimeTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1498) · [`Wln_NtkFromNdr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1530) · [`Wln_NtkRetimeCreateDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1536) · [`Wln_NtkRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1537) · [`Wln_NtkFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1538)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
