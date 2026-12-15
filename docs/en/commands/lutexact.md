# `lutexact`

[简体中文](../../zh/commands/lutexact.md)

Search for a LUT network implementing a truth table under fixed size and width.

![AND4 table 8000 → LUT₁ = a∧b∧c → LUT₂ = LUT₁∧d · A single three-input LUT cannot see all four independent inputs. The second LUT combines r with the remaining input d.](../figures/lutexact.svg)

## When to use

Vary the bounds to study small-function costs.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
lutexact -N 4 -M 2 -K 3 8000
```

## How it works

For `8000`, a three-input LUT can compute `a ∧ b ∧ c`. A second LUT combines that result with `d` to realize the four-input AND.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
lutexact [-NMKTFUS <num>] [-Y string] [-P string] [-iaorfgckdsmpvh] <hex>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the number of input variables | 0 |
| `-M <num>` | the number of K-input nodes | 0 |
| `-K <num>` | the number of node fanins | 2 |
| `-T <num>` | the runtime limit in seconds | 0 |
| `-F <num>` | the number of random functions to try | unused |
| `-U <num>` | the number of positive minterms in the random function | unused |
| `-S <num>` | the random seed for random function generation with -F &lt;num> | 0 |
| `-Y <str>` | charasteristic string of a symmetric function | unused |
| `-P <str>` | Specify a variable permutation such as `abcd_aef` for `S44` | unused |
| `-i` | toggle using incremental solving | no |
| `-a` | toggle using only AND-gates when K = 2 | no |
| `-o` | toggle using additional optimizations | no |
| `-r` | toggle synthesizing a single-rail cascade | no |
| `-f` | toggle fixing LUT inputs in cascade mapping | no |
| `-g` | toggle using Glucose 3.0 by Gilles Audemard and Laurent Simon | no |
| `-c` | toggle using CaDiCal 2.2.0-rc1 by Armin Biere et al | no |
| `-k` | toggle using Kissat 4.0.2 by Armin Biere | no |
| `-d` | toggle dumping decomposed networks into BLIF files | no |
| `-s` | toggle silent computation (no messages, except when a solution is found) | no |
| `-m` | toggle minimum-node solution possibly smaller than "-M &lt;num>" | no |
| `-p` | toggle use specialized permutation when minimizing nodes | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L72) · [`Abc_CommandLutExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1509)

Symbols in the handler · [`Exa7_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1511) · [`Exa8_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1512) · [`Exa8_ManExactSynthesisIter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1513) · [`Exa3_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1514) · [`Exa3_ManExactSynthesis2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1515)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
