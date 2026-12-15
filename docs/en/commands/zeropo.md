# `zeropo`

[简体中文](../../zh/commands/zeropo.md)

Tie an indexed output to constant 0 while retaining its position. Use `-o` for constant 1.

![Select mux in pilot → Force output 1 to zero → Keep all three ports · Setting a constant can remove unused logic. Unlike removepo, zeropo leaves the output indices unchanged.](../figures/zeropo.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
zeropo -N 1
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     13  lev =  7
```

## How it works

After output 1, `mux`, is tied low, the interface still has ten inputs and three outputs. Removing logic used only by that output reduces the AND count from 20 to 13.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
zeropo [-N <num>] [-soh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the zero-based index of the PO to replace | -1 |
| `-s` | performs comb sweep after removimg a PO | yes |
| `-o` | toggles using const 1 instead of const 0 | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L116) · [`Abc_CommandZeroPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L582)

Symbols in the handler · [`Abc_NtkDropOneOutput`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L588)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
