# `&write_truth`

[简体中文](../../zh/commands/gia-write_truth.md)

Export truth tables of GIA outputs. Align input order, bit order and radix when comparing files.

![GIA outputs → Evaluate each function → Ordered truth tables](../figures/gia-write_truth.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

Aliases and shortcuts · `&write_truths`

## Quick start

```abc
read examples/lab/shared.blif
strash
&get
&write_truth truth.txt
```

Output files · `truth.txt`

## How it works

Binary and hexadecimal encode the same output bits. One hexadecimal digit represents four bits.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&write_truth [-rxbph] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-r` | **No effect.** Leaves the truth table in its original bit order. Reverse the bits after export if needed. | — |
| `-x` | toggle writing in the hex notation | yes |
| `-b` | toggle using binary file format | no |
| `-p` | toggle writing PLA format with .type fr | no |
| `-h` | print the help massage | — |

## Pitfalls

Check the input order first. Export the same circuit with and without `-r` to see that the bit order stays the same.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L175) · [`IoCommandWriteTruths`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4211)

Symbols in the handler · [`Abc_Truth6WordNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4279) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4282) · [`Gia_ManForEachCo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4283) · [`Gia_ObjComputeTruthTable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4285) · [`Abc_TtGetBit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4305)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
