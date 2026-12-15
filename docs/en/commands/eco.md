# `eco`

[简体中文](../../zh/commands/eco.md)

Try to generate a local patch that makes an existing circuit satisfy a revised specification.

## When to use

For a related task, see [`&str_eco`](gia-str_eco.md).

## Quick start

This entry cannot currently perform the operation.

## How it works

The handler collects all three filenames, but the called function never reads them. A successful return confirms neither file existence nor a valid repair.

Diagnostic entry points often depend on internal objects. Use a small design to isolate a stage and trace the corresponding handler branch.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L113) · [`Abc_CommandEco`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1574)

Symbols in the handler · [`Abc_NtkEco`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1576)

[`help`](help.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
