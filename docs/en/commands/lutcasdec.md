# `lutcasdec`

[简体中文](../../zh/commands/lutcasdec.md)

Decompose a single-output AIG into a bounded number of LUT stages. Tune direct rails and shared variables between stages.

![Single-output AIG → Budget M stages of K pins → Link LUTs with rails · With four pins per stage, one incoming rail leaves three pins for fresh inputs at each later stage.](../figures/lutcasdec.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`cone`](cone.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
cone -O 0
strash
lutcasdec -K 4 -M 3
print_stats
```

Example output

```text
pilot                         : i/o =   10/    1  lat =    0  nd =     3  edge =     10  cube =     3  lev = 3
```

## How it works

Each stage takes four inputs and the last two reserve one pin each for the preceding stage. The three stages can thus accept `4 + 3 + 3 = 10` distinct inputs, enough for the eight-input `match`.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
lutcasdec [-KMRCSIZNGB <num>] [-F <file>] [-gmlxdvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the number of LUT inputs | 6 |
| `-M <num>` | the maximum delay (the number of stages) | 8 |
| `-R <num>` | the number of direct connections (rails) | 1 |
| `-S <num>` | the random seed for randomized bound-set selection | 0 |
| `-C <num>` | the number of shared variables in each stage | 2 |
| `-I <num>` | the number of iterations when looking for a solution | 10 |
| `-Z <num>` | the number determining how many decompositions are tried | 5 |
| `-N <num>` | the number of support variables (for truth table files only) | unused |
| `-G <num>` | the number of variable groups to consider | 0 |
| `-B <num>` | the number of best groups to use as bound-sets | 0 |
| `-F <file>` | a text file with truth tables in hexadecimal listed one per line | — |
| `-g` | toggle generating random cascade with these parameters | no |
| `-m` | toggle printing column multiplicity statistics | no |
| `-l` | toggle printing level counting statistics | no |
| `-x` | toggle using extended cascade decomposition | no |
| `-d` | toggle dumping non-decomposable functions into a file | no |
| `-v` | toggle verbose printout | no |
| `-w` | toggle additional verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L98) · [`Abc_CommandLutCasDec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L795)

Symbols in the handler · [`Abc_NtkLutCascadeGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L797) · [`Abc_NtkLutCascadeOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L798) · [`Abc_NtkLutCascadeFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L799)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`cone`](cone.md) · [Glossary](../glossary.md)
