# `twoexact`

[简体中文](../../zh/commands/twoexact.md)

Synthesize a function exactly with two-input gates. Optional structural guidance restricts the search.

![Four-input AND → u = a∧b, v = c∧d → Third gate computes u∧v](../figures/twoexact.svg)

## When to use

Look for a small implementation of a given function using two-input gates.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
twoexact -I 4 -N 3 8000
```

## How it works

Each two-input gate can join two independent branches. The four-input AND `8000` needs at least three gates, attained by forming `a ∧ b` and `c ∧ d` and then ANDing both results.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
twoexact [-INTGCDE <num>] [-S str] [-P str] [-abdconugklmtxvh] <hex>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of input variables | 0 |
| `-N <num>` | the number of two-input nodes | 0 |
| `-T <num>` | the runtime limit in seconds | 0 |
| `-G <num>` | the largest allowed gate size (NANDs only) | 0 |
| `-S <str>` | structural guidance from the user | unknown |
| `-P <str>` | fixed input permutation; '_' separates gates, '*' leaves fanin free | none |
| `-C <num>` | number of random candidate permutations to try | 0 |
| `-D <num>` | number of fixed variable positions randomized to '*' in each candidate | 0 |
| `-E <num>` | number of frequent cofactor seed nodes used with -x | 0 |
| `-a` | toggle using only AND-gates (without XOR-gates) | no |
| `-b` | toggle using only NAND-gates | no |
| `-d` | toggle using dynamic constraint addition | no |
| `-c` | toggle dumping CNF into a file | no |
| `-o` | toggle using additional optimizations | no |
| `-n` | toggle ordering internal nodes | no |
| `-u` | toggle using unique fanouts | no |
| `-g` | toggle using Glucose 3.0 by Gilles Audemard and Laurent Simon | no |
| `-k` | toggle using Kissat by Armin Biere | no |
| `-l` | toggle using Kissat by Armin Biere | no |
| `-m` | toggle using CaDiCaL by Armin Biere | no |
| `-t` | toggle trying increasing node counts up to "-N &lt;num>" | no |
| `-x` | toggle smart candidate generation using cofactor seed nodes | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L70) · [`Abc_CommandTwoExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1114)

Symbols in the handler · [`Exa_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1116) · [`Exa_ManExactSynthesis2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1117) · [`Exa_ManExactSynthesis4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1118) · [`Exa_ManExactSynthesis5`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1119) · [`Exa_ManExactSynthesis6`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1120)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
