# `write_truth`

[简体中文](../../zh/commands/write_truth.md)

Write output truth tables to a file. Each extra input doubles the number of rows in a complete table.

![Two independent inputs → Four output values → Pack by assignment index · In the example, AND yields 0, 0, 0, 1 in ascending index order. With bit 0 on the right the truth word reads 1000.](../figures/write_truth.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md)

## Quick start

```abc
read_truth 8
write_truth table.txt
```

Output files · `table.txt`

## How it works

Each output needs two to the power of n bits for n independent inputs. Check bit order on a small cone first.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
write_truth [-xrh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-x` | toggles between bin and hex representation | hex |
| `-r` | toggle reversing bits in the truth table | no |
| `-h` | print the help massage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L174) · [`IoCommandWriteTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4084)

Symbols in the handler · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4133) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4133) · [`Abc_ObjFaninNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4134) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4149) · [`Hop_ManConvertAigToTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4151)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
