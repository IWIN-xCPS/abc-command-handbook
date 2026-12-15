# `print_npn`

[简体中文](../../zh/commands/print_npn.md)

Enumerate the NPN class of a hexadecimal truth table under permutations and input or output complementation.

![Two-input AND → Enumerate NPN choices → Eight distinct functions · Four input phases, two orders and two output phases give 16 choices. Swapping AND inputs duplicates each result.](../figures/print_npn.svg)

## When to use

Use it to see which truth tables you can obtain by reordering inputs or inverting signals.

## Quick start

```abc
print_npn 8
```

Example output

```text
The number of NPN configurations is 16 = 4 complementations * 2 permutations * 2 output polarities.
The number of unique functions 8 (out of 16).  Frequency = 2.  Representative: 1
```

## How it works

Two inputs allow four input phases, two orders and two output phases. The 16 configurations can contain duplicates.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
print_npn [-vh] <truth>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | enable verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L105) · [`Abc_CommandPrintNpn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L883)

Symbols in the handler · [`Dau_PrintNpnFunctions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L885) · [`Abc_TtReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L909)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
