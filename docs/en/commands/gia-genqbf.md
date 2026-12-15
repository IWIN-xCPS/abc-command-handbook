# `&genqbf`

[简体中文](../../zh/commands/gia-genqbf.md)

Build a QBF miter for inductive invariant search. This revision supports one frame and one LUT with enough register inputs.

![One transition frame → One LUT for an invariant → QBF miter for induction](../figures/gia-genqbf.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&genqbf -F 1 -K 2 -N 1
&ps
```

Example output

```text
pipeline : i/o =      7/      1  and =      18  lev =    6 (   6.00)  mem = 0.00 MB
```

## How it works

A two-input LUT supplies 4 truth-table parameters. Adding 1 primary input and 2 current-state bits from the example circuit gives 7 miter inputs.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&genqbf [-FKN num] [-ovh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of time frames for induction | 1 |
| `-K num` | the LUT size | 6 |
| `-N num` | the number of LUTs | 1 |
| `-S str` | Source · Read the string parameter `pStr` | — |
| `-o` | toggle using the last output | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L97) · [`Abc_CommandAbc9GenQbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1257)

Symbols in the handler · [`Gia_GenQbfMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1259)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
