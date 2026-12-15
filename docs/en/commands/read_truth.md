# `read_truth`

[简体中文](../../zh/commands/read_truth.md)

Construct nodes from truth tables. Hexadecimal 8 has bits 1000 and encodes a two-input AND.

![Hex digit 8 → Bits from index 3 to 0 → Two-input AND · The rightmost bit corresponds to input 00. Only index 3, input 11, has a one.](../figures/read_truth.svg)

## When to use

Build a small circuit directly from its truth table without writing a netlist.

Aliases and shortcuts · `rt`

## Quick start

```abc
read_truth 8
print_stats
```

Example output

```text
ex                            : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     1  lev = 1
```

## How it works

With bit zero assigned to the all-zero input, only the high bit of `8` is set. This encodes two-input AND.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
read_truth [-xfh] <truth> <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-x` | toggles between bin and hex notation | hex |
| `-f` | toggles reading truth table(s) from file | no |
| `-h` | prints the command summary | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L137) · [`IoCommandReadTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1485)

Symbols in the handler · [`Extra_FileReadContents`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1525) · [`Abc_SopFromTruthsHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1532) · [`Abc_SopFromTruthsBin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1534) · [`Abc_NtkCreateWithNodes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1544)

[`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
