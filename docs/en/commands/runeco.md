# `runeco`

[简体中文](../../zh/commands/runeco.md)

Compute ECO patch functions from implementation, specification and signal weights in the 2017 ICCAD contest format.

![Design, spec, net weights → Choose taps by cost → ECO patch functions](../figures/runeco.svg)

## When to use

Look for a local patch given the original implementation, a revised specification and candidate signal costs.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
runeco impl.v spec.v weights.txt
```

## How it works

The patch can tap existing implementation signals whose weights describe their costs. `-u` gives each the same cost, making it easier to study the effect of weighting.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
runeco [-T num] [-criuvwh] <implementation> <specification> <weights>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T num` | the timeout in seconds | 0 |
| `-c` | toggle checking that the problem has a solution | no |
| `-r` | toggle using random permutation of support variables | no |
| `-i` | toggle using primary inputs as support variables | no |
| `-u` | toggle using unit weights | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing more verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L100) · [`Abc_CommandRunEco`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L153)

Symbols in the handler · [`Acb_NtkRunEco`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L155)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
