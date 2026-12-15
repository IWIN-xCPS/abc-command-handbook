# `&extract`

[简体中文](../../zh/commands/gia-extract.md)

Extract reusable subexpressions from XOR-rich combinational logic to avoid repeated computation.

![Two XOR expressions → Compute u = a ⊕ b → Reuse u in both outputs · Compute u = a ⊕ b once and reuse it. The adder example saves four ANDs at depth 18.](../figures/gia-extract.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&extract
&ps
```

Example output

```text
i/o =     17/      9  and =      68  lev =   18 (  11.78)  mem = 0.00 MB
```

## How it works

If two sums use `a ⊕ b`, both can share a single computation. The example adder drops from 72 to 68 ANDs and stays at 18 levels.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&extract [-K <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the minimum gate size to consider for extraction | 3 |
| `-a` | toogle extracting ANDs instead of XORs | no |
| `-v` | print verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L160) · [`Abc_CommandAbc9Extract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4287)

Symbols in the handler · [`Abc_NtkShareXorGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4289) · [`Abc_CommandAbc9Shrink`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4325)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
