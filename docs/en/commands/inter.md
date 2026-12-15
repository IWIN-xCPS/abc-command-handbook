# `inter`

[简体中文](../../zh/commands/inter.md)

Build an interpolant covering the on-set and avoiding the off-set. With no files the current network and its complement form the pair.

![On-set and off-set → Separate the two sets → Interpolant function](../figures/inter.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`write_blif`](write_blif.md)

## Quick start

```abc
read examples/flows/and.blif
strash -i
write_blif off.blif
inter examples/flows/and.blif off.blif
print_stats
```

Output files · `off.blif`

Example output

```text
gate                          : i/o =    2/    1  lat =    0  and =      1  lev =  1
```

## How it works

Here `strash -i` builds the complement of AND. Since the two sets are exact complements, the interpolant must agree with AND on every input.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
inter [-rvh] <onset.blif> <offset.blif>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-r` | toggle computing interpolant as a relation | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L143) · [`Abc_CommandInter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2981)

Symbols in the handler · [`Abc_NtkInter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2989) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3015) · [`Abc_ObjXorFaninC`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3023)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`write_blif`](write_blif.md) · [Glossary](../glossary.md)
