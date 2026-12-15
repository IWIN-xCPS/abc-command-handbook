# `fxch`

[简体中文](../../zh/commands/fxch.md)

Use cube hashing to find shared divisors. Bound the number extracted and compare nodes and literals.

![SOP cubes → Hash recurring terms → Shared divisor nodes](../figures/fxch.svg)

## When to use

Before running the example · [`read`](read.md) → [`sop`](sop.md)

## Quick start

```abc
read examples/pilot.blif
sop
fxch
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  cube =    19  lev = 7
```

## How it works

Hash lookup can group identical product terms occurring in separate nodes. The example stays at `nd = 14` and `cube = 19`, so try `-v` to inspect extraction.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
fxch [-N num] [-vwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | max number of divisors to extract during this run | unused |
| `-v` | print verbose information | no |
| `-w` | print additional information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L121) · [`Abc_CommandFxch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1079)

Symbols in the handler · [`Abc_NtkFxchPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1081)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
