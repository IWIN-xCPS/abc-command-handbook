# `%profile`

[简体中文](../../zh/commands/word-profile.md)

Profile arithmetic components in a word-level design to locate operators worth inspecting before bit blasting.

![Arithmetic data path → Classify operators → Operator profile](../figures/word-profile.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

```abc
%read examples/flows/and.v
%profile
```

Example output

```text
Finished printing 0 arithmetic cones.
```

## How it works

The simple AND example has zero arithmetic cones. Compare it with a design containing an adder.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%profile [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L95) · [`Abc_CommandProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1583)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1585) · [`Wlc_WinProfileArith`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1606)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
