# `%blastmem`

[简体中文](../../zh/commands/word-blastmem.md)

Expand memory access ports to study how address selection and data updates affect the word-level network.

![Memory ports → Decode addresses → Read and update logic](../figures/word-blastmem.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%read memory.v
%blastmem
%ps
```

## How it works

A read selects data by address. A write also has to account for enable and address matches.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%blastmem [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L92) · [`Abc_CommandBlastMem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1404)

Symbols in the handler · [`Wlc_NtkMemBlast`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1406) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1407) · [`Wlc_AbcUpdateNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1429)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
