# `&regio`

[简体中文](../../zh/commands/gia-regio.md)

Register both primary inputs and outputs by default while retaining internal structure. Account for the added cycles during verification.

![Input registers → Original internal logic → Output registers · Registering ten inputs and three outputs requires thirteen state bits. The internal 20 ANDs remain.](../figures/gia-regio.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&regio
&ps
```

Example output

```text
pilot    : i/o =     10/      3  ff =     13  and =      20  lev =    7 (   1.00)  mem = 0.00 MB
```

## How it works

The example has ten primary inputs and three primary outputs, so registering both sides gives `ff = 13`. The 20 internal ANDs and the longest seven-level combinational segment remain.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&regio [-iovh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-i` | toggle adding PI flops | yes |
| `-o` | toggle adding PO flops | yes |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L146) · [`Abc_CommandAbc9Regio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L5067)

Symbols in the handler · [`Gia_ManDupRegio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L5069)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
