# `&pipe`

[简体中文](../../zh/commands/gia-pipe.md)

Insert pipeline registers into a combinational graph to limit AIG levels between stages. Outputs gain cycle latency.

![Combinational logic → Insert registers by depth → Extra cycles of latency](../figures/gia-pipe.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&pipe -D 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  ff =      7  and =      20  lev =    4 (   2.00)  mem = 0.00 MB
```

## How it works

Here `-D 4` limits the longest combinational segment to four levels and `ff = 7` counts added register bits. Parallel signals can be registered on the same cycle, so seven bits need not mean seven cycles.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&pipe [-D num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D num` | max AIG levels between the flops | 20 |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L144) · [`Abc_CommandAbc9Pipeline`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4928)

Symbols in the handler · [`Gia_ManDupPipeline`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4930) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4977)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
