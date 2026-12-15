# `&iiff`

[简体中文](../../zh/commands/gia-iiff.md)

An experimental entry for trying an alternative logic mapping method.

## When to use

For a related task, see [`&if`](gia-if.md).

## Quick start

This entry cannot currently perform the operation.

## How it works

The handler reports `Mapping has failed` before replacing the GIA. Run `&if` on that same graph and inspect `&ps` for a LUT cover.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the maximum LUT size | 8 |
| `-C num` | the maximum cut count | 12 |
| `-g` | toggle using gates | no |
| `-c` | toggle using cells | no |
| `-l` | toggle using LUTs | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L115) · [`Abc_CommandAbc9Iiff`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3745)

Symbols in the handler · [`Gia_ManIiffTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3747)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
