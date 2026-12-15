# `orchestrate`

[简体中文](../../zh/commands/orchestrate.md)

Coordinate rewriting, refactoring and resubstitution on local AIG candidates to compare gains from different transformations.

![One AIG region → Compare three transforms → Select by local gain](../figures/orchestrate.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
orchestrate
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  6
```

## How it works

The example keeps 20 ANDs while depth drops from 7 to 6. A local rewrite changes what later nodes can reuse, so gains measured on isolated passes cannot simply be added.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
orchestrate [-KNFZzlvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | (resub)the max cut size (4 <= num <= 16) | 8 |
| `-N <num>` | (resub)the max number of nodes to add (0 <= num <= 3) | 1 |
| `-F <num>` | (resub)the number of fanout levels for ODC computation | 0 |
| `-Z` | (refactor)toggle using zero-cost replacements | yes |
| `-z` | (rw)toggle using zero-cost replacements | yes |
| `-l` | (resub/rw/refactor)toggle preserving the number of levels | yes |
| `-v` | (resub/rw/refactor)toggle verbose printout | no |
| `-w` | (resub/rw/refactor)toggle detailed verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L113) · [`Abc_CommandOrchestrate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L545)

Symbols in the handler · [`Rwr_Precompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L568) · [`Abc_NtkOrchLocal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L571) · [`Abc_NtkOchestration`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L573) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L667) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L685)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
