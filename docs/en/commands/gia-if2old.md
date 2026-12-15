# `&if2old`

[简体中文](../../zh/commands/gia-if2old.md)

An older mapping command for partitioning logic into lookup tables.

## When to use

For a related task, see [`&if2`](gia-if2.md).

## Quick start

This command can stop ABC. Save your design and avoid trying it in your current session.

## How it works

The `-x` branch needs both SCL and GENLIB library data. It matches cells using six-input cuts and replaces the ordinary network on success.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | sets the LUT size for the mapping | 6 |
| `-C num` | the max number of priority cuts (0 < num < 2^12) | 8 |
| `-D num` | sets the delay constraint for the mapping | best possible |
| `-t` | enables using AND/XOR/MUX nodes instead of simple AIG | no |
| `-m` | enables cut minimization by removing vacuous variables | no |
| `-z` | toggles deriving LUTs when mapping into LUT structures | no |
| `-r` | toggles using one round of mapping | no |
| `-c` | toggles mapping for CNF computation | no |
| `-u` | toggles mapping for AIG computation | no |
| `-x` | toggles mapping for standard cells | no |
| `-v` | toggles verbose output | no |
| `-w` | toggles very verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L119) · [`Abc_CommandAbc9If2Old`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4088)

Symbols in the handler · [`Mpm_ManCellMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4090) · [`Mpm_ManLutMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4091) · [`Mpm_ManSetParsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4098) · [`Mpm_LibLutSetSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4210) · [`Mpm_LibLutFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4212)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
