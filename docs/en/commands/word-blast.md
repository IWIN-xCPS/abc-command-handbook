# `%blast`

[简体中文](../../zh/commands/word-blast.md)

Expand word operators into bit-level logic. Inspect individual bits and AND nodes in the GIA workspace.

![Word AND → Split into bit pairs → AND nodes in GIA](../figures/word-blast.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

```abc
%read examples/flows/and.v
%blast
&ps
```

Example output

```text
gate2    : i/o =      2/      1  and =       1  lev =    1 (   1.00)  mem = 0.00 MB
```

## How it works

The two-input AND takes a single node and level here. A bus adder also introduces bitwise carry logic.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%blast [-ORAM num] [-combpwqaydestrfnizvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-O num` | zero-based index of the first word-level PO to bit-blast | -1 |
| `-R num` | the total number of word-level POs to bit-blast | 2 |
| `-A num` | blast adders smaller than this (0 = unused) | 0 |
| `-M num` | blast multipliers smaller than this (0 = unused) | 0 |
| `-c` | toggle using AIG w/o const propagation and strashing | no |
| `-o` | toggle using additional POs on the word-level boundaries | no |
| `-m` | toggle creating boxes for all multipliers in the design | no |
| `-b` | toggle generating radix-4 Booth multipliers with arrival-driven reduction (adapted from Yeh-Jen) | no |
| `-p` | toggle generating radix-4 Booth multipliers with the previous fixed-order reduction | no |
| `-w` | toggle generating Wallace-tree multipliers with arrival-driven reduction | no |
| `-q` | toggle generating non-restoring square root and divider | no |
| `-a` | toggle generating fast adders (carry-look-ahead; arrival-driven with -b, -p, -w) | no |
| `-y` | toggle creating different divide-by-0 condition | no |
| `-d` | toggle creating dual-output multi-output miter | no |
| `-e` | toggle creating miter with output word bits combined | no |
| `-s` | toggle creating decoded MUXes | no |
| `-t` | toggle creating regular multi-output miter | no |
| `-r` | toggle using interleaved variable ordering | no |
| `-f` | toggle dumping signal names into a text file | no |
| `-n` | toggle using improved bit-blasting procedures | no |
| `-i` | toggle to print input names after blasting | no |
| `-z` | toggle saving flop names after blasting | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L91) · [`Abc_CommandBlast`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1170)

Symbols in the handler · [`Wlc_NtkPrintInputInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1172) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1173) · [`Wlc_BstParDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1176) · [`Wlc_NtkCollectMultipliers`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1305) · [`Wlc_NtkCollectAddMult`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1312)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
