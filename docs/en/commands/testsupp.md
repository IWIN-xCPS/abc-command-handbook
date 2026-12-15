# `testsupp`

[简体中文](../../zh/commands/testsupp.md)

Read truth tables, remove variables on which each function is independent and group results by support size.

![Fix x to 0 and 1 → Equal cofactors? → Drop x if equal · If both cofactors agree on every other input, flipping x never changes the result. The function can drop x.](../figures/testsupp.svg)

## When to use

Before running the example · [`testrand`](testrand.md)

## Quick start

```abc
testrand -N 6 -F 8 tables.txt
testsupp tables.txt
```

Output files · `tables.txt` · `tables_06.txt`

Example output

```text
Generated 8 random 6-variable functions and dumped them into file "tables.txt".
Read and support-minimized 8 functions. Total support reduction 48 -> 48 (0.00 %).
The resulting function statistics:
Support size  6 : Dumped      8 truth tables into file "tables_06.txt".
```

## How it works

A variable can be removed if fixing it to 0 and to 1 yields the same function. The example’s `tables_06.txt` stores functions that still depend on six variables.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
testsupp [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L131) · [`Abc_CommandTestSupp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2031)

Symbols in the handler · [`Abc_NtkSuppMinFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2033)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`testrand`](testrand.md) · [Glossary](../glossary.md)
