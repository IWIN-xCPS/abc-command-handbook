# `testcolor`

[简体中文](../../zh/commands/testcolor.md)

Run the built-in color test to check terminal rendering of colored messages.

## When to use

If messages are hard to read, inspect the combinations of foreground and background colors.

## Quick start

```abc
testcolor
```

Example output

```text
Background     00   01   02   03   04   05   06   07   08   09   10   11   12   13   14   15
Foreground 00  Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi
Foreground 01  Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi
…
Foreground 14  Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi
Foreground 15  Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi
```

## How it works

Rows select foreground colors and columns select backgrounds, both numbered 00 through 15. Matching colors can make the text invisible.

Graphical views project objects and dependencies onto vertices and edges. Small cones are useful for tracing an output backwards.

## Options

No short options are listed.

## Pitfalls

Check the renderer and graphical environment. Limit the cone before asking a layout engine to process a large design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L77) · [`Abc_CommandTestColor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1027)

Symbols in the handler · [`Abc_ColorTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1029)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
