# `&scmap`

[简体中文](../../zh/commands/gia-scmap.md)

Map to standard cells using a shared cover that accounts for buffering and gate sizing.

![Candidate cell covers → Weigh buffering and sizing → Choose a shared cover](../figures/gia-scmap.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
read examples/pilot.blif
strash
&get
&scmap
&ps
```

## How it works

Output cones can share a cell. Sharing reduces duplicate area while the added load can affect buffering.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
&scmap [-T <num>] [-qrtsvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T <num>` | the delay floor of -t in ps (0 = the best delay found) | 0 |
| `-q` | toggle quality mapping with windows measured after buffering | no |
| `-r` | toggle quality mapping in a restructuring loop | no |
| `-t` | toggle -r followed by area recovery under a delay target | no |
| `-s` | toggle building synthesis choices for an AIG without choices | yes |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L94) · [`Abc_CommandAbc9Scmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2487)

Symbols in the handler · [`Gia_ManScmapChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2528) · [`Gia_ManScmapTarget`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2530) · [`Gia_ManScmapQuality`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2531) · [`Gia_ManScmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2532)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
