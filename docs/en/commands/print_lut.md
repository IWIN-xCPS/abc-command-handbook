# `print_lut`

[简体中文](../../zh/commands/print_lut.md)

Inspect area and delay by LUT width to understand the library model used by `if` when `-K` is omitted.

![LUT library → Select input width → Area and pin delays](../figures/print_lut.svg)

## When to use

Check how the mapper costs LUTs of different sizes in the active library.

## Quick start

```abc
print_lut
```

Example output

```text
# The area/delay of k-variable LUTs:
# k    area     delay
1      1.00      1.00
2      1.00      1.00
3      1.00      1.00
4      1.00      1.00
```

## How it works

In this example LUTs with one to four inputs all have unit area and delay. A two-input LUT costs as much as a four-input LUT, while cascading two adds a delay level.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
print_lut [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles enabling of verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L62) · [`If_CommandPrintLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L209)

Symbols in the handler · [`If_LibLutPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L245)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
