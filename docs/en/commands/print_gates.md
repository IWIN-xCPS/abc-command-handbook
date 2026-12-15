# `print_gates`

[简体中文](../../zh/commands/print_gates.md)

Count gate types and instances. On a mapped design inspect which cells are used most often.

![14 logic nodes in pilot → Group by function → Share of AND nodes · This run precedes mapping. Nine ANDs, two ORs and three other functions account for the entire network.](../figures/print_gates.svg)

## When to use

Before running the example · [`read`](read.md)

Aliases and shortcuts · `pg`

## Quick start

```abc
read examples/pilot.blif
print_gates
```

Example output

```text
Const        =        0      0.00 %
Buffer       =        0      0.00 %
Inverter     =        0      0.00 %
…
Other        =        3     21.43 %
TOTAL        =       14    100.00 %
```

## How it works

Compare cell distributions under the same library. Frequent small gates need not dominate area.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_gates [-luvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | used library gate names (if mapped) | yes |
| `-u` | update profile before printing it | no |
| `-v` | enable verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L114) · [`Abc_CommandPrintGates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1312)

Symbols in the handler · [`Abc_NtkPrintGates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1320) · [`Abc_NtkPrintGates2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1321)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [Glossary](../glossary.md)
