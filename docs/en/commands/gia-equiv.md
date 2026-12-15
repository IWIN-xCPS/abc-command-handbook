# `&equiv`

[简体中文](../../zh/commands/gia-equiv.md)

Group signals with matching simulation responses as potential equivalents. Prove candidates before merging them.

![Simulate three nodes → Group matching signatures → Prove remaining candidates · A differing bit rules w out. Equal sample words make u and v candidates, but a proof is still needed.](../figures/gia-equiv.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&equiv -v
&ps
```

Example output

```text
cst =      20  cls =      0  lit =      20  unused =      10  proof =     0
cst =       0  cls =      1  lit =       2  unused =      27  proof =     0
cst =       0  cls =      0  lit =       0  unused =      30  proof =     0
…
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
cst =       0  cls =      0  lit =       0  unused =      30  proof =     0
```

## How it works

The initial `cst = 20` counts provisional constant candidates. New samples separate them until `cst = 0` and `cls = 0` indicate no surviving classes.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&equiv [-WFRST num] [-smdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of words to simulate | 31 |
| `-F num` | the number of frames to simulate | 100 |
| `-R num` | the max number of simulation rounds | 20 |
| `-S num` | the max number of rounds w/o refinement to stop | 3 |
| `-T num` | approximate runtime limit in seconds | 0 |
| `-s` | toggle seq vs. comb simulation | no |
| `-m` | toggle miter vs. any circuit | circuit |
| `-d` | toggle using two POs instead of XOR | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L125) · [`Abc_CommandAbc9Equiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2228)

Symbols in the handler · [`Cec_ManSimSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2232) · [`Cec_ManSimulation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2316)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
