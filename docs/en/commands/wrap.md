# `wrap`

[简体中文](../../zh/commands/wrap.md)

Wrap input lines as C print statements in a separate file.

![Text lines → Quote each line → File of C print statements](../figures/wrap.svg)

## When to use

Review quotes and format characters before embedding them into code.

## Quick start

```abc
wrap examples/flows/and.blif wrapped.txt
```

Output files · `wrapped.txt`

## How it works

The first source line is `.model gate`. Inspect `wrapped.txt` to see the first print statement reproduce that line with a trailing newline.

Relative paths start at the working directory of the ABC process. The same script can therefore select different designs.

## Options

```text
wrap [-h] <file> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | Show usage | — |

## Pitfalls

Use a scratch directory. Back up target files and check which paths the command enumerates or changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L145) · [`Abc_CommandWrap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2882)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [Glossary](../glossary.md)
