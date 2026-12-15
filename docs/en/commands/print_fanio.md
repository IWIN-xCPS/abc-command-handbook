# `print_fanio`

[简体中文](../../zh/commands/print_fanio.md)

Report fanin and fanout distributions to identify wide nodes or widely shared signals.

![ab has 2 inputs and 3 users → Nodes per fanin count → Nodes per fanout count · Read each bar as a node count. In pilot, 13 nodes have two fanins and only one node has three fanouts.](../figures/print_fanio.svg)

## When to use

Before running the example · [`read`](read.md)

Aliases and shortcuts · `pfan`

## Quick start

```abc
read examples/pilot.blif
print_fanio
```

Example output

```text
The distribution of fanins and fanouts in the network:
         Number   Nodes with fanin  Nodes with fanout
              1 :                             13
              2 :           13
              3 :            1                 1
Fanins: Max = 3. Ave = 2.07.  Fanouts: Max = 3. Ave =  1.14.
```

## How it works

Fanins are immediate dependencies and fanouts are immediate consumers. Inspect distribution tails to find outliers.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_fanio [-fiscmvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-f` | toggles considering fanins/fanouts of all nodes | no |
| `-i` | toggles considering fanins/fanouts of CI/CO | no |
| `-s` | toggles considering TFO/TFI support sizes of CI/CO | no |
| `-c` | toggles considering TFO/TFI cone sizes of CI/CO | no |
| `-m` | toggles printing MFFC sizes instead of fanouts | no |
| `-v` | toggles verbose way of printing the stats | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L98) · [`Abc_CommandPrintFanio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L486)

Symbols in the handler · [`Abc_NtkPrintFanioNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L532) · [`Abc_NtkPrintFanio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L536)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [Glossary](../glossary.md)
