# `powerdown`

[简体中文](../../zh/commands/powerdown.md)

Use switching probability and critical-path bounds to derive a choice AIG from a LUT network for later power-aware mapping.

![High-activity LUT wires → Add low-activity choices → Remap to check power](../figures/powerdown.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
powerdown
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

`-P` determines which high-activity wires qualify. The reported `and = 20` measures graph size, so remap and measure under the same input probabilities to assess switching activity.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
powerdown [-PN <num>] [-vwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P <num>` | switching propability delta defining power critical edges | 10% |
| `-N <num>` | the max critical path degree for resynthesis (0 < num < 6) | 2 |
| `-l` | Source · Toggle the LUT library setting | — |
| `-v` | toggle printing optimization summary | no |
| `-w` | toggle printing detailed stats for each node | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L77) · [`Abc_CommandPowerdown`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L539)

Symbols in the handler · [`Abc_NtkPowerdown`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L548)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
