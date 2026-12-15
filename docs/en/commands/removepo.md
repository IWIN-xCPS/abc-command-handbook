# `removepo`

[简体中文](../../zh/commands/removepo.md)

Remove a constant output by zero-based index. The default tests for constant 0 and `-z` selects constant 1.

![Three pilot outputs → Tie output 0 low → Delete it and renumber · After removal, mux moves from index 1 to 0. An index saved before this operation may now refer to a different function.](../figures/removepo.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`zeropo`](zeropo.md)

## Quick start

```abc
read examples/pilot.blif
strash
zeropo -N 0
removepo -N 0
print_stats
```

Example output

```text
pilot                         : i/o =   10/    2  lat =    0  and =     14  lev =  5
```

## How it works

The example first ties output 0 low, then removes its port. The final `i/o = 10/2` reflects the remaining outputs shifting forward.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
removepo [-N <num>] [-zh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the zero-based index of the PO to remove | -1 |
| `-z` | toggle removing const1 instead of const0 | const0 |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L118) · [`Abc_CommandRemovePo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L743)

Symbols in the handler · [`Abc_NtkRemovePo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L748)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`zeropo`](zeropo.md) · [Glossary](../glossary.md)
