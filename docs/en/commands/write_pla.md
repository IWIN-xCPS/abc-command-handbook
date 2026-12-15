# `write_pla`

[简体中文](../../zh/commands/write_pla.md)

Export a two-level product cover. Collapse a multilevel network first and inspect the resulting size.

![Start with a ∧ b → List the single on-set cube → Write the two-level cover · The first two bits in 11 1 select the inputs. The final bit sets the output for that pattern.](../figures/write_pla.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md) → [`collapse`](collapse.md)

Aliases and shortcuts · `wp`

## Quick start

```abc
read_truth 8
collapse
write_pla case.pla
```

Output files · `case.pla`

## How it works

Expanding shared intermediate functions to two levels can repeat logic across several cubes.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
write_pla [-M <num>] [-mh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M <num>` | the number of on-set minterms to write | 0 |
| `-m` | toggle writing multi-output PLA | no |
| `-h` | print the help massage | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L170) · [`IoCommandWritePla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3850)

Symbols in the handler · [`Io_WriteMoPlaM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3852) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3895) · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3901)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`read_truth`](read_truth.md) · [`collapse`](collapse.md) · [Glossary](../glossary.md)
