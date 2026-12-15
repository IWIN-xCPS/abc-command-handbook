# `lutexact2`

[简体中文](../../zh/commands/lutexact2.md)

Synthesize a general LUT topology exactly.

![Target function → Search by LUT count → UNKNOWN leaves a gap · An implementation with three LUTs only gives an upper bound if the two-LUT query timed out.](../figures/lutexact2.svg)

## When to use

A solution can replace the current network, so save any design you need first.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
lutexact2 -N 4 -M 2 -K 3 8000
```

## How it works

In minimum search each LUT count has a separate budget. If a smaller count returns UNKNOWN, a solution at a larger count gives only an upper bound.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
lutexact2 [-NMKTCSEB <num>] [-Y string] [-rpamckougjbedsvh] [hex]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | input count, 0..14 | infer from hex, -Y, or network |
| `-M <num>` | maximum LUT count, 0..64 [required] | — |
| `-K <num>` | maximum LUT size, 2..8 | 2 |
| `-T <num>` | CPU time limit per count, including construction | 0: none |
| `-C <num>` | conflict limit per count | 0: none |
| `-S <num>` | CaDiCaL seed, 0..2000000000 | 0 |
| `-E <num>` | encoding: 0 = hybrid, 1 = pins, 2 = cofactors | 0 |
| `-B <num>` | candidate CPU seconds per count; 0 disables | automatic |
| `-Y <str>` | symmetric function values by increasing Hamming weight | — |
| `-r` | toggle single-rail LUT cascades | no |
| `-p` | toggle bounded decomposition candidates | yes |
| `-a` | toggle complete three-LUT test near the coverage bound | yes |
| `-m` | toggle minimum search through M; -T skips UNKNOWN | no |
| `-c` | toggle CaDiCaL instead of Kissat | no |
| `-k` | toggle explicit Kissat selection | no |
| `-o` | toggle complete two-LUT decomposition test | yes |
| `-u` | toggle verified input and node symmetries | yes |
| `-g` | toggle verified simultaneous input-swap symmetries | no |
| `-j` | toggle two-clause consensus for 2:1 muxes | no |
| `-b` | toggle output backward distinguishability | no |
| `-e` | toggle skipping Kissat's initial fast elimination | no |
| `-d` | toggle writing verified solutions to lutexact2_*.blif | no |
| `-s` | toggle printing solutions only | no |
| `-v` | toggle construction and solving statistics | no |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L73) · [`Abc_CommandLutExact2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2019)

Symbols in the handler · [`Bmc_Lut2Number`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2036) · [`Bmc_Lut2Usage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2062) · [`Abc_TtWordNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2081) · [`Abc_TtCountOnes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2082) · [`Abc_TtSetBit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2082)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
