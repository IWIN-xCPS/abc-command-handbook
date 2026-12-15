# `merge`

[简体中文](../../zh/commands/merge.md)

Find LUT pairs meeting topology, support and fanout limits to assess packing opportunities.

![Individual LUTs → Test support and fanout → Candidate LUT pairs](../figures/merge.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
merge
```

Example output

```text
Mergable LUTs =      7. Total cands =      0. Deriving graph =     0.00 sec
GRAPH: Nodes =      0. Edges =      0.  Pairs =      0.  Solving =     0.00 sec
Memory usage stats:  Preprocessing = 0.00 MB.  Solving = 0.00 MB.
```

## How it works

`Mergable LUTs = 7` counts individual LUTs entering screening. `Total cands = 0` shows that no pair passed all tests, explaining the final `Pairs = 0`.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
merge [-NSDLF <num>] [-scwvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the max LUT size for merging (1 < num) | 5 |
| `-S <num>` | the max total support size after merging (1 < num) | 5 |
| `-D <num>` | the max distance in terms of LUTs (0 < num) | 3 |
| `-L <num>` | the max difference in levels (0 <= num) | 2 |
| `-F <num>` | the max number of fanouts to stop traversal (0 < num) | 100 |
| `-s` | toggle the use of nodes without support overlap | no |
| `-c` | toggle the use of TFI/TFO nodes as candidates | no |
| `-v` | toggle printing optimization summary | yes |
| `-w` | toggle printing detailed stats for each node | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L126) · [`Abc_CommandMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1574)

Symbols in the handler · [`Abc_NtkLutMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1580)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
