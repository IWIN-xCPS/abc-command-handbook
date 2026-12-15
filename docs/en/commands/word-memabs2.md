# `%memabs2`

[简体中文](../../zh/commands/word-memabs2.md)

Build an abstract memory representation and update the word-level network before inspecting its size or blasting it into bits.

![Explicit memory → Build abstraction → Updated word network](../figures/word-memabs2.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%read memory.v
%memabs2
%ps
```

## How it works

The handler installs the abstraction as the current word-level network. Save the original for interface and state comparisons.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%memabs2 [-F num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of timeframes | 0 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L90) · [`Abc_CommandMemAbs2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1113)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1115) · [`Wlc_NtkAbstractMem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1147) · [`Wlc_AbcUpdateNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1148)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
