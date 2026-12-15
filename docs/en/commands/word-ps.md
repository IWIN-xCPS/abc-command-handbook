# `%ps`

[简体中文](../../zh/commands/word-ps.md)

Count word-level ports, registers and operators. Use &ps after bit blasting to inspect two-input ANDs.

![Read and.v with %read → Inspect the word-level design → Read port and state counts · Inputs a and b drive one output y. FF = 0 confirms that this example has no flip-flops.](../figures/word-ps.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

```abc
%read examples/flows/and.v
%ps
```

Example output

```text
gate2                : PI =    2  PO =    1  FF =    0  Obj =      0  Mem = 0.003 MB
```

## How it works

Here `PI = 2`, `PO = 1` and `FF = 0` describe a two-input, one-output combinational design.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%ps [-cbamdtovh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle printing cones | no |
| `-b` | toggle printing multipliers | no |
| `-a` | toggle printing adders | no |
| `-m` | toggle printing memories | no |
| `-d` | toggle printing distrubition | no |
| `-t` | toggle printing stats for LHS and RHS | no |
| `-o` | toggle printing all objects | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L84) · [`Abc_CommandPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L449)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L451) · [`Wlc_NtkPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L500) · [`Wlc_NtkProfileCones`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L502) · [`Wlc_NtkPrintNodes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L504) · [`Wlc_NtkPrintMemory`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L508)

[`%read`](word-read.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
