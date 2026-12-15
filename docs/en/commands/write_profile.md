# `write_profile`

[简体中文](../../zh/commands/write_profile.md)

Write only positive entries of the current library profile. The file can be empty if no profile has been loaded.

![Library profile → Keep positive counts → Gate usage file](../figures/write_profile.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read_profile`](read_profile.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read_profile examples/mapping/teaching.profile
write_profile copy.profile
```

Output files · `copy.profile`

Example output

```text
The current profile is written into file "copy.profile".
```

## How it works

The teaching profile has six gate names whose counts sum to 13, so the export contains six rows. Keep it with the same GENLIB for name matching when reloading.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
write_profile [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L207) · [`Mio_CommandWriteProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L743)

Symbols in the handler · [`Mio_LibraryWriteProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L782)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_profile`](read_profile.md) · [Glossary](../glossary.md)
