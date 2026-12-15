# `read_lut`

[简体中文](../../zh/commands/read_lut.md)

Load one or more LUT libraries into successive slots, replacing previous models. Check the active library with `print_lut`.

![LUT library files → Fill successive slots → Inspect with print_lut](../figures/read_lut.svg)

## When to use

Use a library file to tell the mapper which LUT sizes and delays your target supports.

Aliases and shortcuts · `rlut`

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lut target.lut
print_lut
```

## How it works

List input widths consecutively starting at one, with width and area followed by delay on each row. For distinct pin delays, supply them in nondecreasing order.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
read_lut [-vh] <file1> <file2> ... <fileN>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles enabling of verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L61) · [`If_CommandReadLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L104)

Symbols in the handler · [`If_LibLutFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L149) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L160) · [`If_LibLutRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L167)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
