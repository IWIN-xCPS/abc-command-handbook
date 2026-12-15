# `print_genlib`

[简体中文](../../zh/commands/print_genlib.md)

List gates in the active GENLIB library to check functions and costs before mapping. Use `-s` for a compact listing.

![Teaching library → Read function and area → Read pin timing · The two-input AND costs 1.50 area units. The wildcard pin specifies 1.0 delay for both rising and falling transitions in this library.](../figures/print_genlib.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md)

Aliases and shortcuts · `print_library`

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
print_genlib -s
```

Example output

```text
# The genlib library "examples/mapping/teaching.genlib" with 11 gates written by ABC on Tue Dec 15 17:55:10 2026
GATE ZERO      0.00  Y=CONST0;
GATE ONE       0.00  Y=CONST1;
…
GATE XOR2      2.50  Y=(!A*B)+(A*!B); PIN *  UNKNOWN   1   9     1.80     0.00     1.80     0.00
GATE MUX2      2.50  Y=(S*A)+(!S*B);  PIN *  UNKNOWN   1   9     1.50     0.00     1.50     0.00
```

## How it works

The teaching entry `GATE AND2 1.50 Y=A*B` gives the gate name, area and function. The following `PIN` data describes input load and rise/fall delay parameters.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
print_genlib [-savh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | toggles writing short form | no |
| `-a` | toggles writing min-area gates | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L204) · [`Mio_CommandPrintGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L610)

Symbols in the handler · [`Mio_WriteLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L648)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [Glossary](../glossary.md)
