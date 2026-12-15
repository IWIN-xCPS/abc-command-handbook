# `&pfan`

[简体中文](../../zh/commands/gia-pfan.md)

Inspect fanin and fanout distributions and list a requested number of high-fanout nodes to locate heavily shared signals.

![Graph nodes → Count fanins and fanouts → Rank high-fanout signals](../figures/gia-pfan.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&pfan -N 3
```

Example output

```text
The distribution of fanins, fanouts. and MFFCs in the network:
         Number    Nodes with fanin   Nodes with fanout   Nodes with MFFC
              1 :                             18                   1
…
     11 : i/o/c = 2     3     0  l =   1  s =    2  TFI =      1  TFO =     13  C0 =     8  C1 =     5
Memory for logic network =     0.001 MB  Time =     0.00 sec
```

## How it works

The first two `i/o/c` numbers for node 11 are two immediate fanins and three immediate fanouts. The `TFO = 13` count follows the fanout cone farther downstream.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&pfan [-N num] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of high-fanout nodes to explore | 0 |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L126) · [`Abc_CommandAbc9PFan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2537)

Symbols in the handler · [`Gia_ManPrintFanio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2568)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
