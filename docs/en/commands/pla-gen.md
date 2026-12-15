# `|gen`

[简体中文](../../zh/commands/pla-gen.md)

Generate random or specialized products in the PLA workspace and inspect cube and literal counts.

![Three input variables → Generate three full cubes → Nine input literals](../figures/pla-gen.svg)

## When to use

Generate a small example when you want to try PLA commands without an input file.

## Quick start

```abc
|gen -I 3 -O 1 -P 3
|ps
```

Example output

```text
rand_3_1_3       :  In =   3  Out =   1  Cube =       3  LitIn =       9  LitOut =       3  Div =     0
```

## How it works

The example generates three cubes over three inputs and one output, with nine input literals.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
|gen [-IOPS num] [-spvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the number of inputs | 8 |
| `-O num` | the number of outputs | 1 |
| `-P num` | the number of products | 20 |
| `-S num` | ramdom seed (0 <= num <= 1000) | 0 |
| `-s` | toggle generating sorter as a PLA file | no |
| `-p` | toggle generating prime detector | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L62) · [`Abc_CommandGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L291)

Symbols in the handler · [`Pla_GenSorter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L293) · [`Pla_ManPrimesDetector`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L369) · [`Gia_ManRandom`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L372) · [`Pla_ManGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L375) · [`Pla_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L377)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
