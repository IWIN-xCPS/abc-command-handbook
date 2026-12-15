# `&dg`

[简体中文](../../zh/commands/gia-dg.md)

Convert multi-output logic into a decision graph. Use the current GIA by default or learn from an IWLS-format file with `-f`.

![Multi-output logic → Branch on input values → Decision graph](../figures/gia-dg.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&dg
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      29  lev =    9 (   6.67)  mem = 0.00 MB
```

## How it works

A decision on a variable selects between the functions obtained by setting it to 0 and to 1. Reconstruction here grows the graph to 29 ANDs and 9 levels.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&dg [-h] [-f file]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-f` | read from file (in IWLS format) | no |
| `-h` | prints the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L163) · [`Abc_CommandAbc9DecGraph`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4578)

Symbols in the handler · [`Abc_CommandAbc9BCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4615) · [`Gia_ManDecGraphFromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4622) · [`Gia_ManDecGraph`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4624)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
