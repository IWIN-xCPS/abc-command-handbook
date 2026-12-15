# `%cone`

[简体中文](../../zh/commands/word-cone.md)

Extract the logic feeding selected word-level outputs. Output numbering starts at zero.

![Output k (from 0) → Trace dependencies → Word-level cone](../figures/word-cone.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

```abc
%read examples/flows/and.v
%cone -O 0
%ps
```

Example output

```text
Extracting output 0 as a combinational word-level network.
gate2_o0_comb        : PI =    2  PO =    1  FF =    0  Obj =      0  Mem = 0.003 MB
```

## How it works

The example extracts the combinational cone of output zero. It retains dependencies reached from that output.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%cone [-OR num] [-isvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-O num` | zero-based index of the first word-level output to extract | -1 |
| `-R num` | total number of word-level outputs to extract | 1 |
| `-i` | toggle using support composed of all primary inputs | no |
| `-s` | toggle performing extracting sequential cones | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L85) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L538)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L540) · [`Wlc_NtkCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L590) · [`Wlc_NtkNewName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L596) · [`Wlc_NtkMarkCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L597) · [`Wlc_NtkDupDfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L598)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
