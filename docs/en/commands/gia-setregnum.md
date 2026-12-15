# `&setregnum`

[简体中文](../../zh/commands/gia-setregnum.md)

Interpret trailing input and output pairs as register boundaries. Use only when the interface already follows that convention.

![Last N input/output pairs → Interpret as Q and D ports → N register boundaries](../figures/gia-setregnum.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&setregnum -N 1
&ps
```

Example output

```text
pilot    : i/o =      9/      2  ff =      1  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

Each port pair supplies present and next state. This reinterprets the boundary without synthesizing register logic. In this illustration the interface changes from 10 inputs and 3 outputs to 9 inputs and 2 outputs, with `ff = 1`. Use it to observe the change in port counts.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&setregnum [-N num] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | set the number of registers to be the given number | 0 |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L128) · [`Abc_CommandAbc9SetRegNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3474)

Symbols in the handler · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3504) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3509)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
