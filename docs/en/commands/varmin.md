# `varmin`

[简体中文](../../zh/commands/varmin.md)

Test selecting fewer support variables from a difference matrix.

![Difference matrix → Select distinguishing bits → Reduced support candidate](../figures/varmin.svg)

## When to use

Set the combination weight and verify the final selection.

## Quick start

```abc
varmin -N 8 -M 2 -c
```

Example output

```text
M =  2  N =  8 : K =     28   Total =          378  Distinct =       98  Reduction time =     0.00 sec
Solution with 6 variables found.  Covering time =     0.00 sec
Verification successful.
```

## How it works

Choosing two ones in eight positions gives `8 × 7 ÷ 2 = 28` patterns and `28 × 27 ÷ 2 = 378` pairs. `Distinct = 98` counts the remaining differences after deduplication.

Fanin traversal finds structural support. A variable affects the function only if its two cofactors differ on some assignment.

## Options

```text
varmin [-MN <num>] [-ocvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M <num>` | the number of ones in the combination | 4 |
| `-N <num>` | the number of variables in the problem | 20 |
| `-o` | toggle computing reduced difference matrix | no |
| `-c` | toggle verifying the final result | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Restructuring can change the reachable nodes. Check input order before interpreting support indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L133) · [`Abc_CommandVarMin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2158)

Symbols in the handler · [`Abc_SuppTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2160) · [`Abc_SuppReadMinTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2161)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
