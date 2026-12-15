# `attach`

[简体中文](../../zh/commands/attach.md)

Bind existing SOP nodes individually to matching library gates. Use it when node boundaries are fixed and only cell bindings are missing.

![Fixed SOP nodes → Match each function → One gate per matched node](../figures/attach.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/lab/and2.blif
attach
print_stats
```

Example output

```text
Library gates are successfully attached to the nodes.
and2                          : i/o =    2/    1  lat =    0  nd =     1  edge =      2  area = 1.50  delay = 1.00  lev = 1
```

## How it works

The two-input AND in the example matches the teaching library’s `AND2` with area 1.50. If a node needs several gate levels, decompose it first or let `map` select the cover.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
attach [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L84) · [`Abc_CommandAttach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1417)

Symbols in the handler · [`Abc_NtkAttach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1447)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [Glossary](../glossary.md)
