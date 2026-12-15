# `testssw`

[简体中文](../../zh/commands/testssw.md)

Start a sequential sweeping test from a file to compare induction depths on a fixed input.

![Design from file → Set prefix -N and depth -F → Test sequential sweeping](../figures/testssw.svg)

## When to use

Try different induction depths on the same circuit and compare which equivalences are proved.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
testssw -F 2 design.aig
```

## How it works

The option `-F 2` sets induction depth and `-N` controls a separate startup prefix. The test passes a file name to the induction routine and leaves the current network in place.

Diagnostic entry points often depend on internal objects. Use a small design to isolate a stage and trace the corresponding handler branch.

## Options

```text
testssw [-PQNFL num] [-lrfetvh] <file>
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

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L118) · [`Abc_CommandTestSeqSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2213)

Symbols in the handler · [`Fra_FraigInductionTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2219)

[`help`](help.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
