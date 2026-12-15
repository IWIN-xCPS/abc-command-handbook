# `testrand`

[简体中文](../../zh/commands/testrand.md)

Generate hexadecimal truth tables in batches.

![Six variables → 64 bits per truth table → 16 hex digits per function · Six independent inputs give 64 assignments. Packing four output bits per hex digit takes 16 digits.](../figures/testrand.svg)

## When to use

Keep the requested positive minterms within the number of possible input assignments.

## Quick start

```abc
testrand -N 6 -F 8 -M 4 tables.txt
```

Output files · `tables.txt`

Example output

```text
Generated 8 random 6-variable functions with 4 positive minterms and dumped them into file "tables.txt".
```

## How it works

Six inputs give 64 truth-table rows, or 16 hex digits per function. `-M 4` makes four rows true in each function and `-F 8` generates eight functions.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
testrand [-NFMvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the number of input variables | 0 |
| `-F <num>` | the number of random functions to generate | 0 |
| `-M <num>` | the number of positive minterms in the random function | 0 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L69) · [`Abc_CommandTestRand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L110)

Symbols in the handler · [`Abc_NtkRandFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L112)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
