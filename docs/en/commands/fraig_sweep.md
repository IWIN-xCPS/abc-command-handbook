# `fraig_sweep`

[简体中文](../../zh/commands/fraig_sweep.md)

Sweep a logic network for functionally equivalent signals. For a hashed input, use an AIG reduction command.

![Logic network → Find equivalent signals → Share common functions · A common simulation pattern suggests candidates. Merging requires a functional match. Use -w to inspect the classes.](../figures/fraig_sweep.svg)

## When to use

Before running the example · [`read`](read.md)

Aliases and shortcuts · `fs`

## Quick start

```abc
read examples/pilot.blif
fraig_sweep
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  bdd  =    29  lev = 7
```

## How it works

Use `-w` to see equivalence classes and potential merges. The example retains 14 logic nodes and `bdd = 29` describes the size of their function representation.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
fraig_sweep [-evwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-i` | Source · Toggle the `fUseInv` setting | — |
| `-e` | toggle functional sweeping using EXDC | no |
| `-v` | prints verbose information | no |
| `-w` | prints equivalence class information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L110) · [`Abc_CommandFraigSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1254)

Symbols in the handler · [`Abc_NtkFraigSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1262)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
