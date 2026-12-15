# `&sat3`

[简体中文](../../zh/commands/gia-sat3.md)

Run SAT3 on a GIA. The `-s` flag extracts one cone per output. Splitting is the only parsed setting forwarded to the solver.

![Multiple GIA outputs → -s isolates each cone → Independent SAT3 queries](../figures/gia-sat3.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&sat3 -s
```

Example output

```text
Output      0 : SATISFIABLE    Time =     0.00 sec
Output      1 : SATISFIABLE    Time =     0.00 sec
Output      2 : SATISFIABLE    Time =     0.00 sec
Total time =     0.00 sec
```

## How it works

All three queries are `SATISFIABLE`, potentially with different inputs. Conjoin the outputs first to ask for a single assignment that satisfies all three.

A SAT query seeks an assignment satisfying all constraints. For a bad-state query, a satisfying assignment shows how to trigger the violation.

## Options

```text
&sat3 [-C num] [-sivh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | **No effect.** Does not limit the number of solver conflicts. | — |
| `-s` | split multi-output miter into individual outputs | no |
| `-i` | **No effect.** Does not enable incremental solving. Use `-s` to check each output separately. | — |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

For this three-output example, `&sat3 -i` prints a single `Total`. Use `&sat3 -s` to see separate results for outputs 0, 1 and 2.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L84) · [`Abc_CommandAbc9Sat3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1109)

Symbols in the handler · [`Gia_ManSat3Call`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1111)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
