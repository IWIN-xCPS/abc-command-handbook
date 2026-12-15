# `&gen`

[简体中文](../../zh/commands/gia-gen.md)

Originally intended to generate a layered LUT network.

## When to use

For a related task, see [`&genadder`](gia-genadder.md).

## Quick start

This entry cannot currently perform the operation.

## How it works

For a LUT mapping exercise, generate a concrete arithmetic circuit with `&genadder -N 8` and then map it to four-input LUTs with `&if -K 4`.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A num` | the generation algorithm | 0 |
| `-K num` | the number of LUT inputs | 6 |
| `-N num` | the number of LUTs on one level | 256 |
| `-D num` | the number of LUT levels | 8 |
| `-L num` | limit below which we randomize | 0 |
| `-B num` | select best fanins among this many tries | 1 |
| `-M num` | the multiplier type (1=array, 2=booth) | 0 |
| `-x` | toggle using XOR gates | yes |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L88) · [`Abc_CommandAbc9Gen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2013)

Symbols in the handler · [`Extra_CommandGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2015)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
