# `super2`

[简体中文](../../zh/commands/super2.md)

Generate small supergates using only two-input ANDs and inverters to study depth and input-width limits.

![Three inputs, two levels → Compare tried and computed → Read the limits in the name · At level 2, Tried is 496 and Computed is 63. A trial need not yield a new result.](../figures/super2.svg)

## When to use

Limit the number of levels and see which functions AND gates and inverters can still implement.

## Quick start

```abc
super2 -I 3 -L 2
```

Output files · `superI3L2`

Example output

```text
Computing supergates for 3 inputs and 2 levels:
Level 1:  Tried =      28.  Computed =      16.  Runtime =     0.00 sec
Level 2:  Tried =     496.  Computed =      63.  Runtime =     0.00 sec
Writing the output file...
Sorting =     0.00 sec
The supergates are written into file "superI3L2" (0.00 MB).
```

## How it works

At level two the example reports 496 trials and a `Computed` count of 63. The output file name `superI3L2` records the limits of three inputs and two levels.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
super2 [-IL num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the max number of inputs to the supergate | 4 |
| `-L num` | the max number of logic levels of gates | 3 |
| `-v` | enable verbose output | — |
| `-h` | print the help message | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L51) · [`Super_CommandSupergatesAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L82)

Symbols in the handler · [`Super2_Precompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L124)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [Glossary](../glossary.md)
