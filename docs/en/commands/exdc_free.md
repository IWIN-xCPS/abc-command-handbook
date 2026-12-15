# `exdc_free`

[简体中文](../../zh/commands/exdc_free.md)

Remove the external don’t-care network to resume checks over the full input space.

![Design with EXDC → Detach external mask → Full input space](../figures/exdc_free.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`exdc_set`](exdc_set.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
exdc_set examples/flows/or.blif
exdc_free
print_stats
```

Example output

```text
and2                          : i/o =    2/    1  lat =    0  and =      1  lev =  1
```

## How it works

After removal, `print_stats` lists only `and2`. Its two inputs, single output and single AND remain.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
exdc_free [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L137) · [`Abc_CommandExdcFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2320)

Symbols in the handler · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2354)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`exdc_set`](exdc_set.md) · [Glossary](../glossary.md)
