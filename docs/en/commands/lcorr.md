# `lcorr`

[简体中文](../../zh/commands/lcorr.md)

Use one-step induction to identify matching register values and reduce the sequential circuit by merging proven correspondences.

![Initial pair 00 → Apply en = 1 to get 10 → Reject register merge · To reject a merge it takes only one reachable state where the two register values disagree.](../figures/lcorr.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
lcorr
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## How it works

Equal initial values only suggest a candidate. Both registers start at 0, but one cycle with `en=1` yields `10`, ruling out a direct merge.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
lcorr [-PCSX num] [-nvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | number of time frames to use as the prefix | 0 |
| `-C num` | limit on the number of conflicts | 1000 |
| `-S num` | the max number of SAT variables | 1000 |
| `-X num` | the number of iterations of little or no improvement | 0 |
| `-n` | toggle using new algorithm | yes |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L120) · [`Abc_CommandLcorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2487)

Symbols in the handler · [`Abc_NtkDarLcorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2497) · [`Abc_NtkDarLcorrNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2498)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
