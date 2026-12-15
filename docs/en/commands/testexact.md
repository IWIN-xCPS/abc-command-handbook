# `testexact`

[简体中文](../../zh/commands/testexact.md)

Run the built-in check on an exact-synthesis solution file to inspect a saved candidate implementation.

![8-2-1.bool → Read target and LUT budget → Check saved implementation · The name encodes a truth table of 8, LUT width 2 and one node. Check the saved circuit against all four input rows.](../figures/testexact.svg)

## When to use

Check a saved candidate before using the result of an exact synthesis run.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
testexact 8-2-1.bool
```

## How it works

The file name starts with the target truth table, LUT width and node count. The name `8-2-1.bool` describes one two-input AND, encoded by `C1000ab` followed by a blank line.

Diagnostic entry points often depend on internal objects. Use a small design to isolate a stage and trace the corresponding handler branch.

## Options

```text
testexact <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L79) · [`Abc_CommandTestExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2446)

Symbols in the handler · [`Zyx_TestExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2448)

[`help`](help.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
