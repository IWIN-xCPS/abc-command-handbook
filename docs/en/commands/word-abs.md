# `%abs`

[简体中文](../../zh/commands/word-abs.md)

Abstract word-level operators and state elements by width. Start with wide multipliers and check whether the smaller model still exposes the property failure.

![Wide operators → Abstract by bit width → Check for a real failure](../figures/word-abs.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%read model.v
%abs -M 16
```

## How it works

Replacing a wide result by a free input shrinks the bit-level problem while admitting values the operator cannot produce.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%abs [-AMXFIL num] [-dxvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A num` | minimum bit-width of an adder/subtractor to abstract | 1000000000 |
| `-M num` | minimum bit-width of a multiplier to abstract | 1000000000 |
| `-X num` | minimum bit-width of a MUX operator to abstract | 1000000000 |
| `-F num` | minimum bit-width of a flip-flop to abstract | 1000000000 |
| `-I num` | maximum number of CEGAR iterations | 1000 |
| `-L num` | maximum number of each type of signals | 1000000000 |
| `-d` | toggle using another way of creating abstractions | no |
| `-x` | toggle XORing outputs of word-level miter | yes |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing verbose PDR output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L86) · [`Abc_CommandAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L805)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L807) · [`Wlc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L810) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L902) · [`Wlc_NtkAbsCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L905)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
