# `dump_equiv`

[简体中文](../../zh/commands/dump_equiv.md)

Compare internal signals in two BLIF files and write cross-network equivalence classes to trace differently named logic.

![Two BLIF networks → Match internal functions → Equivalence classes on disk](../figures/dump_equiv.svg)

## When to use

Trace equivalent internal logic when signal names have changed.

## Quick start

```abc
dump_equiv examples/pilot.blif examples/pilot.blif matches.txt
```

Output files · `matches.txt`

Example output

```text
Matched 10 vars by name.
```

## How it works

`Matched 10 vars by name` reports alignment of ten variables by name. Inspect `matches.txt` for the functional matches between internal signals.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
dump_equiv [-C num] [-nvh] <file1.blif> <file2.blif> <file_dump_equiv.txt>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the maximum number of conflicts at each node | 1000 |
| `-n` | enable matching of primary inputs by name | yes |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L111) · [`Abc_CommandDumpEquiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1336)

Symbols in the handler · [`Abc_NtkDumpEquiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1338) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1380) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1383)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
