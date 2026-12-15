# `range`

[简体中文](../../zh/commands/range.md)

Encode the AIG’s attainable output combinations as one node to study which output patterns can occur together.

![AIG input assignments → Collect possible outputs → One node encoding the range](../figures/range.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
range
print_stats
```

Example output

```text
range                         : i/o =    3/    1  lat =    0  nd =     1  edge =      3  cube =  1024  lev = 1
```

## How it works

The new node has three inputs corresponding to the original outputs. The value `cube = 1024` cannot mean 1024 distinct outputs because three bits admit at most eight patterns.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
range [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L129) · [`Abc_CommandRange`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1752)

Symbols in the handler · [`Abc_NtkCreateFromRange`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1778)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
