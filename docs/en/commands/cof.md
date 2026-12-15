# `cof`

[简体中文](../../zh/commands/cof.md)

Fix an input or logic node to 0 or 1 to study the remaining circuit under that assignment.

![f(x,y) = x ∧ y → Fix x = 1 → f(1,y) = y](../figures/cof.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
cof a 0
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    15  edge =     29  cube =    19  lev = 7
```

## How it works

Fixing `a=0` forces the eight-input AND `match` low. The node count actually reaches 15 because replacement can add a constant node before simplification.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
cof [-h] <node> <const>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L130) · [`Abc_CommandCof`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1805)

Symbols in the handler · [`Abc_NtkFindCi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1842) · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1844) · [`Abc_ObjReplaceByConstant`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1856)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
