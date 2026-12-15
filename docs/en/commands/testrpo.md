# `testrpo`

[简体中文](../../zh/commands/testrpo.md)

Run the RPO test algorithm on a function file.

![Function file → Set variable count → Test RPO under a threshold](../figures/testrpo.svg)

## When to use

Set variable count and search threshold to match the experiment.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
testrpo functions.txt
```

## How it works

The variable count fixes the truth-table length. Check file layout and bit order on a hand-computable function.

Diagnostic entry points often depend on internal objects. Use a small design to isolate a stage and trace the corresponding handler branch.

## Options

```text
testrpo [-NT <num>] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T <num>` | the number of recursions accepted before abort | INFINITE |
| `-N <num>` | the number of support variables (binary files only) | unused |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L129) · [`Abc_CommandTestRPO`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1908)

Symbols in the handler · [`Abc_RpoTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1909)

[`help`](help.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
