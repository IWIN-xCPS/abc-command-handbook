# `&write_cnf`

[简体中文](../../zh/commands/gia-write_cnf.md)

Export CNF constraints for the GIA. Check how outputs are constrained before passing the file to a SAT solver.

![GIA outputs → Encode constraints → CNF for a SAT solver](../figures/gia-write_cnf.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&write_cnf out.cnf
```

Output files · `out.cnf`

Example output

```text
CNF stats: Vars =     19. Clauses =      35. Literals =      107. Time =     0.00 sec
```

## How it works

The 35 clauses contain 107 literal occurrences over 19 variables here. Auxiliary variables also take IDs.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&write_cnf [-Kaiovh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the LUT size (3 <= num <= 8) | 8 |
| `-a` | toggle using new algorithm | yes |
| `-i` | toggle using AIG object IDs as CNF variables | no |
| `-o` | toggle adding OR clause for the outputs | yes |
| `-v` | toggle printing verbose information | no |
| `-h` | print the help massage | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L162) · [`IoCommandWriteCnf2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2922)

Symbols in the handler · [`Jf_ManDumpCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2924) · [`Mf_ManDumpCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2925) · [`Sdm_ManCanRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2980)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
