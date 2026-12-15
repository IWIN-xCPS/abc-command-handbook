# `icut`

[简体中文](../../zh/commands/icut.md)

Enumerate sequential cuts with Ivy. Vary the leaf limit to inspect the local scope available for sequential rewriting.

![Register boundaries → Enumerate Ivy cuts → Count trivial cuts separately](../figures/icut.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
icut -K 4
```

Example output

```text
All =      1. Minus =      1. Triv =      2.   Node =      1. Satur =      0.  Time =     0.00 sec
```

## How it works

`Node = 1` counts one logic node and `Satur = 0` means no node reached cut storage capacity. `Triv` lists trivial cuts separately.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
icut [-K num] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the number of cut inputs (2 <= num <= 6) | 5 |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L149) · [`Abc_CommandICut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3346)

Symbols in the handler · [`Abc_NtkIvyCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3350)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
