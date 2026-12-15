# `&pms`

[简体中文](../../zh/commands/gia-pms.md)

Summarize miter outputs by whether they have collapsed to constant zero. Every other output is labeled sat without a fresh SAT query.

![Miter outputs → Check for constant zero → Others labeled sat · Only constant zero is recognized here. The sat label does not imply that a witness was found.](../figures/gia-pms.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md) → [`&miter`](gia-miter.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&miter orig.aig
&pms
```

Output files · `orig.aig`

Example output

```text
Status of 1 outputs of the miter: 0=unsat
Total sat = 0. Total unsat = 1.
```

## How it works

Here the circuit is compared with itself, so the difference output simplifies to zero and appears as `0=unsat`. For a `sat` entry, run a solver and check for an assignment that makes that output one.

A verification status belongs to a particular design, output and solver run. Scripts can use it to choose the next action.

## Options

```text
&pms [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Avoid stale results after loading or solving another design. Handle open, proved and refuted outcomes separately.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L127) · [`Abc_CommandAbc9Pms`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2590)

Symbols in the handler · [`Abc_CommandAbc9PFan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2607) · [`Gia_ManForEachPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2611) · [`Gia_ObjFaninLit0p`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2616)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [`&miter`](gia-miter.md) · [Glossary](../glossary.md)
