# `collapse`

[简体中文](../../zh/commands/collapse.md)

Build global output BDDs and collapse the network. Bound live BDD nodes to control memory on functions with large support.

![Two cases of a multiplexer → Select between a and b → One BDD rooted at s · The root tests s and the leaves here denote the remaining functions. A multi-level circuit can become one node per output even when its decision diagram is large.](../figures/collapse.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `clp`

## Quick start

```abc
read examples/pilot.blif
strash
collapse
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     3  edge =     18  bdd  =    20  lev = 1
```

## How it works

Here `nd = 3` gives one logic node per output and `bdd = 20` measures the representation of those functions. Even a single logic level can require a large BDD.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
collapse [-B <num>] [-L file] [-rodxvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-B <num>` | limit on live BDD nodes during collapsing | 1000000000 |
| `-L file` | the log file name | no logging |
| `-r` | toggles dynamic variable reordering | yes |
| `-o` | toggles reverse variable ordering | no |
| `-d` | toggles dual-rail collapsing mode | no |
| `-x` | toggles dumping file "order.txt" with variable order | no |
| `-v` | print verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L115) · [`Abc_CommandCollapse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L192)

Symbols in the handler · [`Abc_NtkCollapse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L273) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L276) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L295)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
