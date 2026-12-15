# `&genrel`

[简体中文](../../zh/commands/gia-genrel.md)

Enumerate feasible assignments for specified window input and output node IDs and write the Boolean relation for local synthesis.

![Window boundary nodes → Enumerate feasible values → Write a Boolean relation · For the selected two-input AND, only one of the four possible input pairs can produce 1.](../figures/gia-genrel.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&genrel -I 1,2 -O 3 rel.txt
```

Output files · `rel.txt` · `rel_rel.pla`

## How it works

`-I 1,2 -O 3` selects two input nodes and one output node. For the example AND gate the relation pairs `11` with `1` and the other three input patterns with `0`.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&genrel [-I n1,n2,...nN] [-O m1,m2,...,mM] [-vh] <filename>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I list` | comma-separated list of window inputs | undefined |
| `-O list` | comma-separated list of window outputs | undefined |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L90) · [`Abc_CommandAbc9GenRel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2211)

Symbols in the handler · [`Gia_ManGenRel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2213)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
