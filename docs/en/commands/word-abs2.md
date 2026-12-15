# `%abs2`

[简体中文](../../zh/commands/word-abs2.md)

Use the second word-level abstraction engine. Keep width thresholds fixed when comparing its refinement rounds and verdict with %abs.

![Fixed width thresholds → Refine with engine 2 → Compare with %abs](../figures/word-abs2.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%read model.v
%abs2 -M 16
```

## How it works

This path invokes `Wlc_NtkAbsCore2`. Compare how much logic each round restores and the final verification status.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%abs2 [-AMXFI num] [-xvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A num` | minimum bit-width of an adder/subtractor to abstract | 1000000000 |
| `-M num` | minimum bit-width of a multiplier to abstract | 1000000000 |
| `-X num` | minimum bit-width of a MUX operator to abstract | 1000000000 |
| `-F num` | minimum bit-width of a flip-flop to abstract | 1000000000 |
| `-I num` | maximum number of CEGAR iterations | 1000 |
| `-x` | toggle XORing outputs of word-level miter | yes |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing verbose PDR output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L88) · [`Abc_CommandAbs2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L935)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L937) · [`Wlc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L940) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1018) · [`Wlc_NtkAbsCore2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1021)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
