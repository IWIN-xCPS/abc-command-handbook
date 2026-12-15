# `&reduce`

[简体中文](../../zh/commands/gia-reduce.md)

Merge redundant nodes using existing equivalence classes on the graph. Reduce only with relationships established reliably.

![Trusted equivalence classes → Choose representatives → Merge redundant nodes](../figures/gia-reduce.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read classified.aig
&reduce
&ps
```

## How it works

The default path remaps equivalence classes after merging. The `-a` branch uses all relations and follows with sequential structural cleanup, so unverified candidates call for particular care.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&reduce [-advh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle merging all equivalences | no |
| `-d` | toggle using dual-output merging | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L135) · [`Abc_CommandAbc9Reduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3553)

Symbols in the handler · [`Gia_ManEquivReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3586) · [`Gia_ManSeqStructSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3587) · [`Gia_ManEquivReduceAndRemap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3591)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
