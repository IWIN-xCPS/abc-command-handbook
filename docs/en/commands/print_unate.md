# `print_unate`

[简体中文](../../zh/commands/print_unate.md)

Check whether outputs are unate in each input. A variable that can both raise and lower an output under different conditions is binate.

![Raise a from 0 to 1 → Hold b fixed in each trial → Both inputs are positive unate · Raising a never lowers the output. Swapping a and b gives the same argument for b.](../figures/print_unate.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md) → [`strash`](strash.md)

Aliases and shortcuts · `pun`

## Quick start

```abc
read_truth 8
strash
print_unate
```

Example output

```text
Shared BDD size =      7 nodes.
Ins/Outs =    2/   1.  Total supp =     2.  Total unate =     2.
Glob BDDs =     0.01 sec
Unateness =     0.00 sec
Total     =     0.01 sec
```

## How it works

Compare the cofactors for one input set to zero and one. If the latter is never smaller, the function is positive unate in that input.

Fanin traversal finds structural support. A variable affects the function only if its two cofactors differ on some assignment.

## Options

```text
print_unate [-bnvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggle BDD-based or SAT-based computations | BDD |
| `-n` | toggle naive BDD-based computation | no |
| `-v` | enable verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Restructuring can change the reachable nodes. Check input order before interpreting support indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L110) · [`Abc_CommandPrintUnate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1080)

Symbols in the handler · [`Abc_NtkPrintUnate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1087)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
