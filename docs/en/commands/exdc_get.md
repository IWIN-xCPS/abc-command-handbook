# `exdc_get`

[简体中文](../../zh/commands/exdc_get.md)

Promote the attached external don’t-care circuit to the current network to inspect excluded inputs.

![Attached EXDC → Extract mask as logic → Mask is current network](../figures/exdc_get.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`exdc_set`](exdc_set.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
exdc_set examples/flows/or.blif
exdc_get
print_stats
```

Example output

```text
gate                          : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     2  lev = 1
```

## How it works

The name changes to `gate` and `cube = 2` reflects the OR patterns `1-` and `-1`. Back up first if you need the original AND.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
exdc_get [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L138) · [`Abc_CommandExdcGet`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2376)

Symbols in the handler · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2407)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`exdc_set`](exdc_set.md) · [Glossary](../glossary.md)
