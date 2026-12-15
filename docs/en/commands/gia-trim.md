# `&trim`

[简体中文](../../zh/commands/gia-trim.md)

Remove unused inputs and selected constant outputs. Check port correspondence after this interface change.

![Original ports → Drop unused inputs → Trim selected constant outputs](../figures/gia-trim.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&trim
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

This example keeps ten inputs and three outputs. Restore port correspondence before equivalence checking if trimming changes it.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&trim [-V num] [-iocpdh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-V num` | the value (0 or 1) of POs to remove | both |
| `-i` | toggle removing PIs | yes |
| `-o` | toggle removing POs | yes |
| `-c` | toggle additionally removing POs fed by PIs | no |
| `-p` | toggle additionally removing duplicated POs | no |
| `-d` | toggle using dual-output miter | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L159) · [`Abc_CommandAbc9Trim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4036)

Symbols in the handler · [`Gia_ManDupTrimmed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4088) · [`Gia_ManDupTrimmed2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4091) · [`Gia_ManDupTrimmed3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4097)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
