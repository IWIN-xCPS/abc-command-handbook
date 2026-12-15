# `&odc`

[简体中文](../../zh/commands/gia-odc.md)

Force the node to zero and one, then negate the combined output difference. A one marks an unobservable change in this revision, opposite to the polarity described by help.

![Force node to 0 and 1 → NOR the output differences → 1 means no visible change · Each d is an output XOR difference. ODC = 1 only if every difference is zero. A directly visible node has ODC = 0.](../figures/gia-odc.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&odc -N 3
&print_truth
```

Example output

```text
Output        0 : 0x0
```

## How it works

Node 3 directly drives an output, so toggling it is always observable. No input assignment is a don’t-care and `&print_truth` reports `0x0`. The help formatter prints a varying integer for `-v`. The handler initializes verbose output to off.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&odc [-N num] [-vh]
```

The default for `-v` comes from the handler. The integer printed by help is unreliable.

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the node ID | undefined |
| `-v` | toggles printing verbose information | off (source) |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L170) · [`Abc_CommandAbc9Odc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5173)

Symbols in the handler · [`Gia_ManDupOdc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5175) · [`Gia_ObjIsAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5208) · [`Gia_ManObj`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5208)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
