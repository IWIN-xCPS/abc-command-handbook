# `print_kmap`

[简体中文](../../zh/commands/print_kmap.md)

Display a node's truth table as a Karnaugh map to spot adjacent assignments that can be grouped.

![Truth word 1000 → Rows b, columns a → Only a = b = 1 is high · In this two-variable map the sole 1 has no adjacent 1 to group with. Both input literals are essential.](../figures/print_kmap.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md)

Aliases and shortcuts · `pk`

## Quick start

```abc
read_truth 8
print_kmap
```

Example output

```text
Truth table: 8
 b \ a
    0   1
…
1 | 0 | 1 |
  +---+---+
```

## How it works

Gray-code order makes adjacent cells differ in one variable. Combining adjacent ones eliminates that variable.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
print_kmap [-nh] <node>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-n` | toggles real/dummy fanin names | real |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L112) · [`Abc_CommandPrintKMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1224)

Symbols in the handler · [`Abc_NodePrintKMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1231) · [`Abc_NtkShow6VarFunc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1251) · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1272) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1272) · [`Abc_ObjIsNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1273)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
