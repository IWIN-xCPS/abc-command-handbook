# `cut`

[简体中文](../../zh/commands/cut.md)

Enumerate cuts with bounded leaf count in an AIG to see which cones can fit into one LUT.

![AND tree rooted at r → Cut at u and v → Cut at a, b, c and d · For u = ab, v = cd and r = uv, both green leaf sets determine r. A limit of K = 2 admits only the two-leaf choice shown.](../figures/cut.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
cut -K 4
```

Example output

```text
Cut computation statistics:
Current cuts      =       22. (Trivial = 11.)
Peak cuts         =       33.
…
Map    =     0.00 sec
TOTAL =     0.00 sec
```

## How it works

With `-K 4` each cut may have at most four leaves. Of the 22 current cuts reported here, 11 are trivial cuts consisting only of the root.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
cut [-K num] [-M num] [-tfdxyglzamjvosh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | max number of leaves (3 <= num <= 12) | 5 |
| `-M num` | max number of cuts stored at a node | 1000 |
| `-t` | toggle truth table computation | yes |
| `-f` | toggle filtering of duplicated/dominated | yes |
| `-d` | toggle dropping when fanouts are done | no |
| `-x` | toggle computing only DAG cuts | yes |
| `-y` | toggle computing only tree cuts | no |
| `-g` | toggle computing only global cuts | no |
| `-l` | toggle computing only local cuts | no |
| `-z` | toggle fancy computations | no |
| `-a` | toggle recording cut functions | yes |
| `-m` | toggle delay-oriented FPGA mapping | no |
| `-j` | toggle removing fanouts due to XOR/MUX | no |
| `-v` | toggle printing verbose information | no |
| `-o` | Source · Toggle the oracle option | — |
| `-s` | toggle creating library of 6-var functions | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L140) · [`Abc_CommandCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2674)

Symbols in the handler · [`Abc_NtkCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2682) · [`Abc_NtkCutsOracle`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2683) · [`Cut_OracleStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2810) · [`Cut_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2811) · [`Cut_OracleStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2816)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
