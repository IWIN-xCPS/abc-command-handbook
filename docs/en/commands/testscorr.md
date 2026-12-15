# `testscorr`

[简体中文](../../zh/commands/testscorr.md)

Compute sequential equivalences from a design file and write the results to a separate file for offline analysis.

![Sequential design file → Compute equivalent signals → Save classes to a file](../figures/testscorr.svg)

## When to use

Save sequential equivalence classes for analysis in a later step.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
testscorr design.aig equivalents.txt
```

## How it works

The handler also updates the current network. Options `-f` and `-s` select incompatible candidate sets and supplying both stops the command before it reads the design.

Diagnostic entry points often depend on internal objects. Use a small design to isolate a stage and trace the corresponding handler branch.

## Options

```text
testscorr [-CS num] [-nfsvh] <file_in> <file_out>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | limit on the number of conflicts | 100 |
| `-S num` | limit on refinement iterations (-1=no limit, 0=after BMC, etc) | -1 |
| `-n` | toggle between "scorr" and "&scorr" | scorr |
| `-f` | toggle reporting only flop/flop equivs | no |
| `-s` | toggle reporting only flop/flop and flop/node equivs | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L119) · [`Abc_CommandTestScorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2377)

Symbols in the handler · [`Abc_NtkTestScorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2379)

[`help`](help.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
