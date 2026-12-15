# `&dg2`

[简体中文](../../zh/commands/gia-dg2.md)

Learn a multi-output circuit from combinational functions with up to 16 inputs. Quality mode adds `&dc3` and favors shallower area ties.

![Up to 16 inputs → Learn decision structure → Multi-output circuit](../figures/gia-dg2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&dg2
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      29  lev =    9 (   6.67)  mem = 0.00 MB
```

## How it works

Without `-q` the example matches `&dg` at 29 ANDs and 9 levels. A build with CUDD is needed to measure any extra benefit of quality mode.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&dg2 [-fqvh] [file]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-f` | read from file (in IWLS format) | no |
| `-q` | toggle area optimization using shared input/output bases | no |
| `-v` | toggle printing quality-mode progress | no |
| `-h` | prints the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L164) · [`Abc_CommandAbc9DecGraph2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4652)

Symbols in the handler · [`Gia_ManDecGraph2FromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4703) · [`Gia_ManDecGraph2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4705)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
