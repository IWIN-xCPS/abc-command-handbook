# `&exorcism`

[简体中文](../../zh/commands/gia-exorcism.md)

Heuristically combine cubes in an exclusive sum of products and write a file. Start from the current graph or an existing ESOP file.

![ESOP cubes → Combine compatible cubes → Write reduced expression](../figures/gia-exorcism.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&exorcism result.esop
```

Output files · `result.esop`

## How it works

`-C` caps the starting cover and the final cube count depends on minimization. At the default verbosity of 0, the example silently writes `result.esop`.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
&exorcism [-Q N] [-V N] [-C N] -q [file_in] <file_out>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-Q N` | minimization quality | 2 |
| `-V N` | verbosity level | 0 |
| `-C N` | maximum number of cubes in startign cover | 20000 |
| `-q` | toggle using quantum cost | no |
| `-v` | Source · Toggle verbose output | — |
| `-h` | Show usage | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L169) · [`Abc_CommandAbc9Exorcism`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5028)

Symbols in the handler · [`Abc_ExorcismMain`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5030) · [`Abc_ExorcismNtk2Esop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5031) · [`Eso_ManCompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5033) · [`Io_ReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5116) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5134)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
