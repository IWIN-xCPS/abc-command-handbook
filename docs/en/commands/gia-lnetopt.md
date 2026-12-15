# `&lnetopt`

[简体中文](../../zh/commands/gia-lnetopt.md)

Optimize an LNet circuit using input support size, output grouping and a sample threshold. Success replaces the current GIA.

![Support and output groups → Apply sample thresholds → Update GIA on success](../figures/gia-lnetopt.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&lnetopt -I 10 -O 1 inputs.bin
```

## How it works

Set `-I` large enough for the union of the inputs used by a group. Outputs depending on a and b, and on b and c, need at least three inputs when processed together.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&lnetopt [-IORX num] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the input support size | 6 |
| `-O num` | the output group size | 2 |
| `-R num` | patterns are cares starting this value | 0 |
| `-X num` | the number of optimization rounds | 20 |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L140) · [`Abc_CommandAbc9LNetOpt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3177)

Symbols in the handler · [`Gia_ManPerformLNetOpt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3179) · [`Gia_ManPerformLNetOptNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3180) · [`Abc_CommandAbc9BCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3247)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
