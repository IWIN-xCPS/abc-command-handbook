# `print_profile`

[简体中文](../../zh/commands/print_profile.md)

Print positive gate counts from the active GENLIB profile. See `print_gates` for the actual mapped instance histogram.

![Recorded gate counts → Show positive entries → Compare selected counts · These counts come from teaching.profile. NOR2 has four recorded uses. Loading a different circuit alone does not update the profile.](../figures/print_profile.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read_profile`](read_profile.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read_profile examples/mapping/teaching.profile
print_profile
```

Example output

```text
AND2                           1
AND3                           3
INV                            2
MUX2                           1
NOR2                           4
XOR2                           2
```

## How it works

The line `NOR2 4` assigns a usage count of four to NOR2 in the loaded profile. The count lives in the gate library, so it can be printed before a circuit is loaded.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
print_profile [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | **No effect.** Does not shorten the report. | — |
| `-a` | **No effect.** Does not change which entries are reported. | — |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L208) · [`Mio_CommandPrintProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L806)

Symbols in the handler · [`Mio_LibraryWriteProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L844)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_profile`](read_profile.md) · [Glossary](../glossary.md)
