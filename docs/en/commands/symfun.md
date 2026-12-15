# `symfun`

[简体中文](../../zh/commands/symfun.md)

Define a symmetric function by input Hamming weight.

![Three inputs → Weights 0,1,2,3 → 1110 describes NAND · A symmetric function depends only on the count of ones. For NAND the output first falls to zero at weight 3.](../figures/symfun.svg)

## When to use

For example, `000111` is true when at least three of five inputs are true.

## Quick start

```abc
symfun 000111
print_stats
```

Example output

```text
fee8e880
ex                            : i/o =    5/    1  lat =    0  nd =     1  edge =      5  cube =    16  lev = 1
```

## How it works

An N+1 character string lists outputs for weights 0 through N. Three-input NAND thus uses `1110`, while the help example `1000` is true only for all-zero inputs.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
symfun [-N num] [-cvh] <ones>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | prints truth tables of all N-var symmetric functions | not used |
| `-c` | toggle generating a counter | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L80) · [`Abc_CommandSymFun`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1277)

Symbols in the handler · [`Ntk_SymFunGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1279) · [`Abc_SopGenerateCounters`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1317) · [`Abc_NtkCreateWithNodes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1319) · [`Abc_TtSymFunGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1352) · [`Extra_PrintHexadecimalString`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1354)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
