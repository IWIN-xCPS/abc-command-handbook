# `outdec`

[简体中文](../../zh/commands/outdec.md)

Decompose the first AIG output using prime implicants. This implementation supports terms with one or two literals.

![First AIG output → Find prime implicants → Terms of 1 or 2 literals](../figures/outdec.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
outdec -L 2
print_stats
```

Example output

```text
Property cone size =      3    1-lit primes =     0    2-lit primes =     1
and2                          : i/o =    2/    2  lat =    0  and =      1  lev =  1
```

## How it works

An AND requires both inputs high. Neither literal alone suffices, explaining the zero one-literal primes and one two-literal prime.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
outdec [-Lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L num` | the number of literals in the primes | 1 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L143) · [`Abc_CommandOutdec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2730)

Symbols in the handler · [`Abc_NtkDarOutdec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2732)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
