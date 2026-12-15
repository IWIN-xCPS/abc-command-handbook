# `ssweep`

[简体中文](../../zh/commands/ssweep.md)

Check and merge equivalent sequential AIG signals with k-induction. Configure the initial prefix and induction depth separately.

![Initial prefix → Check equality by k-induction → Merge on success](../figures/ssweep.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `ssw`

## Quick start

```abc
read examples/flows/safe.blif
strash
ssweep -F 1
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    0  and =      0  lev =  0
```

## How it works

Setting both registers would require `en` to be both 0 and 1 in the same cycle. Starting from `00`, the bad output stays low, so the registers and AND gates can all disappear.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
ssweep [-PQNFL <num>] [-lrfetvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | max partition size (0 = no partitioning) | 0 |
| `-Q num` | partition overlap (0 = no overlap) | 0 |
| `-N num` | number of time frames to use as the prefix | 0 |
| `-F num` | number of time frames for induction (1=simple) | 1 |
| `-I num` | Source · Set a positive implication limit | — |
| `-L num` | max number of levels to consider (0=all) | 0 |
| `-i` | Source · Toggle using implications | — |
| `-r` | toggle AIG rewriting | no |
| `-f` | toggle fraiging (combinational SAT sweeping) | no |
| `-l` | toggle latch correspondence only | no |
| `-e` | toggle writing implications as assertions | no |
| `-t` | toggle using one-hotness conditions | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L116) · [`Abc_CommandSeqSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1695)

Symbols in the handler · [`Abc_NtkDarSeqSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1700)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
