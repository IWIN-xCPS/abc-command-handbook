# `print_mint`

[简体中文](../../zh/commands/print_mint.md)

Count satisfying assignments of each local BDD node function. Collapse first to examine complete output functions.

![Node 14 of pilot → Enumerate local inputs → Count rows with output 1 · The AND node depends on two inputs. Of four possible assignments only 11 contributes a minterm.](../figures/print_mint.svg)

## When to use

Before running the example · [`read`](read.md) → [`bdd`](bdd.md)

## Quick start

```abc
read examples/pilot.blif
bdd
print_mint
```

Example output

```text
ObjId  14 : SuppSize =     2   MintCount =                                1
ObjId  15 : SuppSize =     2   MintCount =                                1
ObjId  16 : SuppSize =     2   MintCount =                                1
…
ObjId  26 : SuppSize =     2   MintCount =                                2
ObjId  27 : SuppSize =     2   MintCount =                                2
```

## How it works

The first row has `SuppSize = 2` and `MintCount = 1`. Only one of four local input combinations makes the output true.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
print_mint [-svwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-v` | enable verbose output | no |
| `-w` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L107) · [`Abc_CommandPrintMint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L936)

Symbols in the handler · [`Abc_ObjFaninNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L976) · [`Cudd_CountMinterm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L977)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`bdd`](bdd.md) · [Glossary](../glossary.md)
