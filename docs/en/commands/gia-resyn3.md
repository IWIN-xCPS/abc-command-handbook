# `&resyn3`

[简体中文](../../zh/commands/gia-resyn3.md)

Alternate balancing, rewriting and refactoring on a GIA using level information to guide replacements.

![Level information → Balance and rewrite → Refactor within depth bound](../figures/gia-resyn3.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&resyn3
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      19  lev =    4 (   3.67)  mem = 0.00 MB
```

## How it works

In the verbose log, `RewriteZ` and `RefactorZ` allow a change with zero immediate node savings. The resulting structure can make a shorter path possible during the next balancing pass.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&resyn3 [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L124) · [`Abc_CommandAbc9Resyn3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2196)

Symbols in the handler · [`Gia_ManResyn3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2198)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
