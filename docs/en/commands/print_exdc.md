# `print_exdc`

[简体中文](../../zh/commands/print_exdc.md)

Inspect statistics of the attached external don't-care network to understand which inputs a comparison may exclude.

![Design a ∧ b → External mask a ∨ b → Report the mask network · The reported two products describe the OR mask. The original AND has only one product.](../figures/print_exdc.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`exdc_set`](exdc_set.md)

Aliases and shortcuts · `pex = print_exdc -d`

## Quick start

```abc
read examples/lab/and2.blif
strash
exdc_set examples/flows/or.blif
print_exdc
```

Example output

```text
EXDC network statistics:
gate                          : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     2  lev = 1
```

## How it works

External don’t-cares identify assignments on which outputs need not be constrained. Check them against the environment assumptions. The example uses `exdc_set` to attach a separate OR network. Look for `EXDC network statistics`. The numbers below it describe the auxiliary network.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
print_exdc [-dh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | Source · Toggle short output | — |
| `-d` | toggles printing don't-care percentage | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L94) · [`Abc_CommandPrintExdc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L276)

Symbols in the handler · [`Abc_NtkSpacePercentage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L283) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L322) · [`Abc_ObjChild0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L323) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L323) · [`Abc_NtkPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L341)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`exdc_set`](exdc_set.md) · [Glossary](../glossary.md)
