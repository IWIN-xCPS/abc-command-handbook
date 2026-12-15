# `allexact`

[简体中文](../../zh/commands/allexact.md)

Search for an implementation of a hexadecimal truth table under fixed input count, gate width and node budget.

![Three-input AND → First gate computes a∧c → Second combines with b](../figures/allexact.svg)

## When to use

Use `-e` to enumerate solutions.

## Quick start

```abc
allexact -I 3 -K 2 -N 2 80
```

Output files · `80-2-2.bool`

Example output

```text
        0    1    2    3
  4    13   14   15    1
  3     8    9   10    0
…
Dumped solution into file "80-2-2.bool".
Added = 0.  Tried = 0.  Total runtime =     0.00 sec
```

## How it works

Read upward from the lower index. Node 03 computes `a ∧ c` and node 04 ANDs it with `b`. Two `1000` tables implement a three-input AND.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
allexact [-MIKN <num>] [-ianevh] <hex>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M <num>` | the majority support size (overrides -I and -K) | 0 |
| `-I <num>` | the number of input variables | 0 |
| `-N <num>` | the number of K-input nodes | 0 |
| `-K <num>` | the number of node fanins | 2 |
| `-i` | toggle using incremental solving | no |
| `-a` | toggle using only AND-gates when K = 2 | no |
| `-n` | toggle using node ordering by fanins | no |
| `-e` | toggle enumerating all solutions | no |
| `-g` | Source · Toggle the Glucose solver | — |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L76) · [`Abc_CommandAllExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1985)

Symbols in the handler · [`Zyx_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1987) · [`Bmc_EsParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1990)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
