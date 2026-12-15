# `majexact2`

[简体中文](../../zh/commands/majexact2.md)

Search for positive three-input majority networks for monotone functions.

![Hex table E8 → Search monotone networks → One MAJ gate suffices · E8 has four high bits for input words 011, 101, 110 and 111. Exactly those four words contain at least two ones.](../figures/majexact2.svg)

## When to use

The hexadecimal table `E8` represents three-input majority.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
majexact2 -N 1 E8
```

## How it works

Positive majority gates are monotone in each input. If raising an input can lower the target output, this gate set cannot implement the target.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
majexact2 [-INTSCEBP <num>] [-fmrckqevuh] [hex]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | number of input variables, 0..15 | infer from hex/network |
| `-N <num>` | gate bound, 0..64 | 1 |
| `-T <num>` | runtime limit per count in seconds, 0 = unlimited | 0 |
| `-S <num>` | candidate/CaDiCaL random seed, 0..2000000000 | 0 |
| `-C <num>` | conflict limit per count, 0 = unlimited | 0 |
| `-E <num>` | encoding: 0 = pins, 1 = pairs, 2 = counters | 0 |
| `-P <num>` | alias for -B, retained for existing scripts | — |
| `-B <num>` | candidate seconds per count with -q; 0 disables | 120 |
| `-f` | toggle using constant fanins | no |
| `-m` | toggle minimum search through N; -T skips UNKNOWN | no |
| `-r` | toggle restricting the network to a cascade | no |
| `-c` | toggle using CaDiCaL instead of Kissat | no |
| `-k` | toggle explicit Kissat selection | no |
| `-q` | toggle bounded candidate search before SAT | no |
| `-e` | toggle skipping initial Kissat elimination | no |
| `-v` | toggle verbose printout | no |
| `-u` | toggle input and node symmetry breaking | yes |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L69) · [`Abc_CommandMajExact2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L828)

Symbols in the handler · [`Bmc_Maj2ReadInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L841) · [`Bmc_ExactRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L887) · [`Abc_TtWordNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L890) · [`Abc_TtCopy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L891) · [`Abc_TtMinBase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L893)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
