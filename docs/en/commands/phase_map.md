# `phase_map`

[简体中文](../../zh/commands/phase_map.md)

Try complementary gate implementations to save area in a mapped network. Check path delay separately afterward.

![Mapped logic → Try complementary gates → Compare mapped area](../figures/phase_map.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
phase_map
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## How it works

A replacement with inverted output polarity requires compensation downstream. The pass accepts only positive net area savings, so extra inverters can cancel the original gain.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
phase_map [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L81) · [`Abc_CommandPhaseMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1160)

Symbols in the handler · [`Abc_NtkChangePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1162)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
