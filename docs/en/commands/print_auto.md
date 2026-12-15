# `print_auto`

[简体中文](../../zh/commands/print_auto.md)

Look for XOR shifts that preserve an output function. Try complementing both inputs of a two-input XOR.

![f = a ⊕ b → Flip both input bits → ¬a ⊕ ¬b = f](../figures/print_auto.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md) → [`strash`](strash.md)

## Quick start

```abc
read_truth 6
strash
print_auto
```

Example output

```text
Output #  0: Inputs =  2. AutoK =  1.
The cumulative statistics for all outputs:
Ins=  2 InMax=  2   Outs=  1 Auto=  1   SumK=  1 KMax= 1 Supp=  2   Time=0.00
```

## How it works

For a mask m, the test is whether `f(x) = f(x XOR m)` for every x. The all-zero mask always works.

Fanin traversal finds structural support. A variable affects the function only if its two cofactors differ on some assignment.

## Options

```text
print_auto [-O <num>] [-nvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-O <num>` | (optional) the 0-based number of the output | all |
| `-n` | enable naive BDD-based computation | no |
| `-v` | enable verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Restructuring can change the reachable nodes. Check input order before interpreting support indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L111) · [`Abc_CommandPrintAuto`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1147)

Symbols in the handler · [`Abc_NtkAutoPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1154)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
