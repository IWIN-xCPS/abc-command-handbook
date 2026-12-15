# `casexact`

[简体中文](../../zh/commands/casexact.md)

Search for a single-rail LUT cascade in which each stage passes one result forward.

![First LUT uses a,b,c → Pass one signal r → Next LUT uses r,d,e · One input of the second LUT carries r. The two three-input LUTs can therefore cover five external signals.](../figures/casexact.svg)

## When to use

The three-input table `80` can cause an abnormal exit.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
casexact -N 4 -K 3 -M 2 8000
```

## How it works

In a cascade of two three-input LUTs, one second-stage pin carries the first result. This leaves room for at most five distinct primary inputs.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
casexact [-NMKTFUSB <num>] [-Y string] [-P string] [-fmdpjckebqsvh] [hex]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | number of PIs, 2..14 [infer from truth table, -Y, or network] | — |
| `-M <num>` | LUT count, 1..64; upper bound with -m [required, or infer from -P] | — |
| `-K <num>` | LUT size, 2..8, no larger than N | 2 |
| `-T <num>` | solver time limit per LUT count, in seconds | 0: unlimited |
| `-F <num>` | synthesize this many random functions [requires -N] | — |
| `-U <num>` | exactly this many 1-minterms with -F | random density |
| `-S <num>` | random seed, 0..2000000000 | 0 |
| `-B <num>` | candidate seconds per count with -q; 0 disables | automatic |
| `-Y <str>` | N+1 binary values for a symmetric function, by increasing weight | — |
| `-P <str>` | Set ordered PI positions, for example `abcd_aef` or `a*cd_***` at `K=4` and `M=2` | — |
| `-f` | toggle fixing a random template covering all PIs | no |
| `-m` | toggle minimum LUT-count search through M | no |
| `-d` | toggle solution dumps to casexact_*.blif and .v | no |
| `-p` | toggle fixed alternating low/high PI groups | no |
| `-j` | toggle two consensus clauses per 2:1 rail mux | no |
| `-c` | toggle using CaDiCaL instead of Kissat | no |
| `-k` | toggle explicit Kissat selection | no |
| `-e` | toggle shared-input rail phase normalization | no |
| `-b` | toggle final-stage backward distinguishability clauses | no |
| `-q` | toggle guided cascade and input-placement probes | no |
| `-s` | toggle printing only solutions and the -F summary | no |
| `-v` | toggle CNF construction and solver timings | no |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L74) · [`Abc_CommandCasExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2538)

Symbols in the handler · [`Bmc_EsParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2549) · [`Bmc_CasReadNumber`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2558) · [`Bmc_CasUsage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2589) · [`Bmc_ExactRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2639) · [`Abc_TtSymFunGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2677)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
