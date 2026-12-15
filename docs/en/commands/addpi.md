# `addpi`

[简体中文](../../zh/commands/addpi.md)

Supply a dummy input when the network has no primary inputs. Existing input interfaces stay unchanged.

![No primary inputs → Add dummy input → One primary input](../figures/addpi.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md)

## Quick start

```abc
read_truth 0
addpi
print_stats
```

Example output

```text
ex                            : i/o =    1/    1  lat =    0  nd =     1  edge =      0  cube =     0  lev = 0
```

## How it works

For constant 0, `i/o = 1/1` but `edge = 0`. The added port exists without affecting the constant output.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
addpi [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L120) · [`Abc_CommandAddPi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L899)

Symbols in the handler · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L925) · [`Abc_NtkCreatePi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L926) · [`Abc_ObjAssignName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L927) · [`Abc_NtkOrderCisCos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L928)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read_truth`](read_truth.md) · [Glossary](../glossary.md)
