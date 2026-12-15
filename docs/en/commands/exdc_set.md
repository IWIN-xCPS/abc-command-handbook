# `exdc_set`

[简体中文](../../zh/commands/exdc_set.md)

Attach external don’t-cares from a file. Marked inputs may permit implementation differences, so verify the mask first.

![External mask file → Attach to current design → Excluded input patterns](../figures/exdc_set.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
exdc_set examples/flows/or.blif
print_stats
```

Example output

```text
and2                          : i/o =    2/    1  lat =    0  and =      1  lev =  1
gate                          : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     2  lev = 1
```

## How it works

The two statistics lines describe the main `and2` network and the external don’t-care network `gate`. The latter holds on all inputs except `00`.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
exdc_set [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L139) · [`Abc_CommandExdcSet`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2429)

Symbols in the handler · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2466) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2474) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2487)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
