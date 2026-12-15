# `%memabs`

[简体中文](../../zh/commands/word-memabs.md)

Alternate memory abstraction and counterexample checks to reduce the amount of stored state represented explicitly during verification.

![Memory state → Abstract storage → Check counterexample](../figures/word-memabs.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%read memory.v
%memabs -I 10
```

## How it works

Check whether same-address operations in the candidate trace can coexist. Infeasible accesses guide further refinement.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%memabs [-I num] [-dwvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | maximum number of CEGAR iterations | 1000 |
| `-d` | toggle dumping abstraction as an AIG | no |
| `-w` | toggle printing verbose PDR output | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L89) · [`Abc_CommandMemAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1049)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1051) · [`Wlc_NtkMemAbstract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1089)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
