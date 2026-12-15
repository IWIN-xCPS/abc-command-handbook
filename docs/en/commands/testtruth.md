# `testtruth`

[简体中文](../../zh/commands/testtruth.md)

Report AND counts and levels for a binary batch of truth tables.

![Binary truth tables → Build logic for each → AND counts and levels](../figures/testtruth.svg)

## When to use

Supply enough functions because the implementation prints the first five entries.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
testtruth tables06.bin
```

## How it works

The first run of digits in the supplied path gives the variable count, so `tables06.bin` means six variables. Earlier digits in a directory name can cause the wrong table width to be used.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
testtruth [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L130) · [`Abc_CommandTestTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1984)

Symbols in the handler · [`Kit_TruthTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1986)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
