# `%short_names`

[简体中文](../../zh/commands/word-short_names.md)

Assign short names to word-level objects for compact output. Keep the original design for signal-level debugging.

![Original signal names → Assign compact IDs → Shorter exported names](../figures/word-short_names.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

```abc
%read examples/flows/and.v
%short_names
%ps
```

Example output

```text
gate2                : PI =    2  PO =    1  FF =    0  Obj =      0  Mem = 0.003 MB
```

## How it works

Short identifiers simplify naming. Compare port counts and preserve a name mapping for waveform inspection.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%short_names [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L96) · [`Abc_CommandShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1627)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1629) · [`Abc_CommandProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1647) · [`Wlc_NtkShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1650)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
