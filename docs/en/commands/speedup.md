# `speedup`

[简体中文](../../zh/commands/speedup.md)

Add alternatives near critical paths of a LUT network and return a choice AIG. Remap to assess any delay improvement.

![Critical LUT paths → Add structural choices → Remap to compare delay](../figures/speedup.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
speedup
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     25 (choice = 1)  lev =  7
```

## How it works

Here `choice = 1` records a structural choice in a candidate AIG of depth 7. Remap with the same `-K 4` before comparing with the original three-level LUT network.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
speedup [-PN <num>] [-lvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P <num>` | delay delta defining critical path for library model | 5% |
| `-N <num>` | the max critical path degree for resynthesis (0 < num < 6) | 2 |
| `-l` | toggle using unit- or LUT-library-delay model | unit |
| `-v` | toggle printing optimization summary | no |
| `-w` | toggle printing detailed stats for each node | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L99) · [`Abc_CommandSpeedup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L160)

Symbols in the handler · [`Abc_NtkSpeedup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L169)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
