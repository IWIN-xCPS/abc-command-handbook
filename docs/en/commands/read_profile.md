# `read_profile`

[简体中文](../../zh/commands/read_profile.md)

Load gate usage into the current GENLIB library for profile-aware mapping. Match the library’s gate names to the profile first.

![teaching.profile → Match names in GENLIB → Check a few updated counts · The second field is the count. Repeating a gate name replaces its previous count, so two rows for NOR2 do not add together.](../figures/read_profile.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md)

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

Each row pairs a gate name and an integer count, such as `NOR2 4`. A repeated name overwrites the earlier count, while an unknown name is reported and skipped.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
read_profile [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | Jumps to usage despite the description printed in help | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L206) · [`Mio_CommandReadProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L673)

Symbols in the handler · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L710) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L713) · [`Mio_LibraryReadProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L720)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [Glossary](../glossary.md)
