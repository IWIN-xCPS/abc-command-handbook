# `unbuffer`

[简体中文](../../zh/commands/unbuffer.md)

Collapse buffer trees in a mapped network. Inverter removal also needs to track input polarity.

![Buffered network → Collapse buffer trees → Direct driver connections](../figures/unbuffer.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
unbuffer
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## How it works

Two cascaded inverters restore the original polarity, while three still require one inversion. Collapsing a tree depends on the parity of the inversion count along each branch.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
unbuffer [-ivh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-i` | toggle removing interters | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L116) · [`Scl_CommandUnBuffer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1096)

Symbols in the handler · [`Abc_SclUnBufferPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1129) · [`Abc_SclUnBufferPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1131)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
