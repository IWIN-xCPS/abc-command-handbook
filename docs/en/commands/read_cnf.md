# `read_cnf`

[简体中文](../../zh/commands/read_cnf.md)

Build a logic network from a CNF file. Invoke a solver separately for satisfiability.

![Two clauses in tiny.cnf → OR within each clause → AND the clauses · Variables 1 and 2 denote a and b. The second clause forces b = 1, so (a ∨ ¬b) ∧ b simplifies to a ∧ b. Zero ends a clause.](../figures/read_cnf.svg)

## When to use

Use it when the input to your next step is an existing CNF formula.

## Quick start

```abc
read_cnf examples/lab/tiny.cnf
print_stats
```

Example output

```text
ex                            : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     2  lev = 1
```

## How it works

Each clause is a disjunction. Conjoining them yields the formula, represented here by a two-input, one-output network.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
read_cnf [-mh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-m` | toggles generating multi-output network | no |
| `-h` | prints the command summary | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L138) · [`IoCommandReadCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1578)

Symbols in the handler · [`Io_FileReadCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1580) · [`Abc_NtkCreateWithNodes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1620)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [Glossary](../glossary.md)
