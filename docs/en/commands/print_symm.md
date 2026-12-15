# `print_symm`

[简体中文](../../zh/commands/print_symm.md)

Find input variables whose exchange preserves an output function, useful for checking symmetric operators and interchangeable pins.

![f(a,b) = a ∧ b → Exchange a and b → f(b,a) = f(a,b)](../figures/print_symm.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md) → [`strash`](strash.md)

Aliases and shortcuts · `psy`

## Quick start

```abc
read_truth 8
strash
print_symm
```

Example output

```text
Total func supps   =        2.
Total struct supps =        2.
Sat runs SAT       =        0.
…
TOTAL        =     0.00 sec
The total number of symmetries is 1.
```

## How it works

A pair is symmetric if swapping it leaves the output unchanged on every assignment. The inputs of AND are an example.

Fanin traversal finds structural support. A variable affects the function only if its two cofactors differ on some assignment.

## Options

```text
print_symm [-bnrvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggle BDD-based or SAT-based computations | SAT |
| `-n` | enable naive BDD-based computation | no |
| `-r` | enable dynamic BDD variable reordering | yes |
| `-v` | enable verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Restructuring can change the reachable nodes. Check input order before interpreting support indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L109) · [`Abc_CommandPrintSymms`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1000)

Symbols in the handler · [`Abc_NtkSymmetries`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1008) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1052)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
