# `write_sorter_cnf`

[简体中文](../../zh/commands/write_sorter_cnf.md)

Generate a CNF test instance for a sorting network.

![Sorter parameters → Generate sorting clauses → CNF test instance](../figures/write_sorter_cnf.svg)

## When to use

Set the bit count and the number of bits asserted high. This example also creates sorter4.blif.

## Quick start

```abc
write_sorter_cnf -N 4 -Q 2 sort.cnf
```

Output files · `sort.cnf` · `sorter4.blif`

Example output

```text
Hierarchy reader flattened 18 instances of logic boxes and left 0 black boxes.
Hierarchy reader flattened 18 instances of logic boxes and left 0 black boxes.
```

## How it works

The four-input example also creates `sorter4.blif`. Retain it to trace CNF variables back to logic.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
write_sorter_cnf [-N <num>] [-Q <num>] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of sorter bits | 16 |
| `-Q num` | the number of bits to be asserted to 1 | 4 |
| `-h` | print the help massage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L173) · [`IoCommandWriteSortCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4014)

Symbols in the handler · [`Abc_NtkWriteSorterCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4020)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
