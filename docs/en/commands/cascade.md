# `cascade`

[简体中文](../../zh/commands/cascade.md)

Try to implement the output function as a chain of lookup tables.

![Output BDD → Try chained LUTs → Return a copy of the AIG · The backend tries a cascade decomposition but returns a copy of the original AIG. Compare the returned network before using it.](../figures/cascade.svg)

## When to use

For a related task, see [`lutcasdec2`](lutcasdec2.md).

## Quick start

This command can stop ABC. Save your design and avoid trying it in your current session.

## How it works

The backend builds global BDDs and runs the cascade experiment. This version returns a copy of the AIG supplied to the experiment, so a later `print_stats` cannot tell you the cascade’s LUT count.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the number of LUT inputs | 12 |
| `-c` | check equivalence after synthesis | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L97) · [`Abc_CommandCascade`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L697)

Symbols in the handler · [`Abc_NtkCascade`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L703) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L756)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
