# `bseval`

[简体中文](../../zh/commands/bseval.md)

Evaluate candidate bound sets for decomposing a hexadecimal truth table.

![AND4 table 8000 → Fix two variables → Two columns 0, a∧b](../figures/bseval.svg)

## When to use

Variable count fixes the table length and bound-set size is specified separately.

## Quick start

```abc
bseval -I 4 -B 2 8000
```

Example output

```text
Function: 0x8000
The column multiplicity of the 4-var function with bound-sets of size 2 is 2.
```

## How it works

`8000` encodes a four-input AND. Fixing two variables leaves either constant 0 or the AND of the other pair, giving a `column multiplicity` of 2.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
bseval [-IBSRM <num>] [-avh] <hex>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of input variables | 0 |
| `-B <num>` | the number of bound set variables | 0 |
| `-S <num>` | the number of shared variables | 0 |
| `-R <num>` | the number of random functions to try | unused |
| `-M <num>` | the number of positive minterms in the random function | unused |
| `-a` | toggle trying all bound sets of this size | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L101) · [`Abc_CommandBsEval`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1201)

Symbols in the handler · [`Abc_BSEvalOneTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1203) · [`Abc_BSEvalBestTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1204) · [`Abc_BSEvalBestGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1205) · [`Abc_Base2Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1281) · [`Abc_TtReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1303)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
