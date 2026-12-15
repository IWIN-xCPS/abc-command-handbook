# `print_factor`

[简体中文](../../zh/commands/print_factor.md)

Print factored expressions for logic nodes. Compare a sum of products with the expression after common factors are pulled out.

![ab + ac → Factor out a → a(b + c)](../figures/print_factor.svg)

## When to use

Before running the example · [`read`](read.md)

Aliases and shortcuts · `pf`

## Quick start

```abc
read examples/pilot.blif
print_factor
```

Example output

```text
    ab = (ab)
   abc = (abc)
  abcd = (abcd)
…
cd_xor = (c # d)
parity = (k # cd_xor)
```

## How it works

For example, `ab + ac` factors into `a(b+c)`, reducing literal occurrences in the expression.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
print_factor [-snh] <node>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | toggles printing SOP instead of FF | FF |
| `-n` | toggles real/dummy fanin names | real |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L101) · [`Abc_CommandPrintFactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L613)

Symbols in the handler · [`Abc_NodePrintSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L615) · [`Abc_NtkPrintSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L616) · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L663) · [`Abc_NodePrintFactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L672) · [`Abc_NtkPrintFactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L679)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
