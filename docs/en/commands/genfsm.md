# `genfsm`

[简体中文](../../zh/commands/genfsm.md)

Generate a random KISS machine with chosen input, output, state and transition counts for testing finite-state tools.

![State and port counts → Generate random transitions → KISS state machine](../figures/genfsm.svg)

## When to use

Generate a small state machine for trying a KISS reader or exploring state transitions.

## Quick start

```abc
genfsm -I 3 -O 1 -S 4 -L 8 machine.kiss
```

Output files · `machine.kiss`

## How it works

The example writes `machine.kiss`. The log can omit the table. Distinguish the number of states from the number of transition rows in the file.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
genfsm [-IOSLPQ num] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the number of input variables | 30 |
| `-O num` | the number of output variables | 1 |
| `-S num` | the number of state variables | 20 |
| `-L num` | the number of lines (product terms) | 100 |
| `-P num` | percentage propability of a variable present in the input cube | 10 |
| `-Q num` | percentage propability of a variable present in the output cube | 100 |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L76) · [`Abc_CommandGenFsm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L893)

Symbols in the handler · [`Abc_GenFsm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L895)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
