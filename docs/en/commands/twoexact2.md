# `twoexact2`

[简体中文](../../zh/commands/twoexact2.md)

Build a two-input-gate synthesis problem from a truth table or current network and install the implementation on success.

![Truth table or network → Search two-input gates → Install solution on success](../figures/twoexact2.svg)

## When to use

Use this search when you want the new two-input implementation to become the current network.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
twoexact2 -N 3 8000
```

## How it works

The default `-N 3` requests three gates. Adding `-m` makes three the search ceiling, and keeping leading zeros in the hexadecimal table preserves the inferred input count.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
twoexact2 [-NTSB <num>] [-madckgevh] [hex]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | node count, 0..64; upper bound with -m [required] | — |
| `-T <num>` | CPU time limit per node count in seconds | 0: unlimited |
| `-S <num>` | random seed for row order and solver, 0..2000000000 | 0 |
| `-B <num>` | candidate CPU seconds per count with -g; 0 disables | 90 |
| `-m` | toggle minimum search from the coverage bound | no |
| `-a` | toggle AND nodes with complemented edges only | no |
| `-d` | toggle dumping complete CNFs to twoexact2_*.cnf | no |
| `-c` | toggle full-CNF CaDiCaL instead of incremental bsat | no |
| `-k` | toggle full-CNF Kissat instead of incremental bsat | no |
| `-g` | toggle candidate search and CaDiCaL repair, up to 6 inputs | no |
| `-e` | toggle cofactor bounds and difference clauses | no |
| `-v` | toggle construction and solving details | no |
| `-h` | print this help | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L71) · [`Abc_CommandTwoExact2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2183)

Symbols in the handler · [`Bmc_EsParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2192) · [`Bmc_TwoNumber`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2199) · [`Bmc_TwoUsage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2212) · [`Bmc_ExactRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2237) · [`Abc_TtWordNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2239)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
