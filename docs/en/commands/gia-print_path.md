# `&print_path`

[简体中文](../../zh/commands/gia-print_path.md)

Report long combinational paths by sequential endpoint category, separating input-to-register, register-to-register and output paths.

![Sequential endpoints → Group by start and end → Longest paths by type](../figures/gia-print_path.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&print_path -s
```

Example output

```text
Grouped critical combinational paths:
 rank paths   lev    source       sink
    1 1         1    PI[0]  pi0   RI[0] ri0
…
  RO->PO : paths =       1  max levels =      1
  RO->RI : paths =       0  max levels =      0
```

## How it works

`RI` is a register’s data input and `RO` is its output. Each of the two `PI→RI` paths crosses one logic level here, then a clock edge is needed to continue from the register output.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&print_path [-N num] [-vsh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | number of path groups to print | 10 |
| `-v` | toggle printing one AIG path for each path group | no |
| `-s` | toggle printing endpoint category summary | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L135) · [`Abc_CommandAbc9PrintPath`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L3075)

Symbols in the handler · [`Gia_ManPrintPath`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L3077)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
