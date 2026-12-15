# `saucy3`

[简体中文](../../zh/commands/saucy3.md)

Analyze functional symmetry to find interchangeable inputs. Restrict analysis to one output if needed.

![f = a∧b → Swap a and b → b∧a = f · Swapping a and b leaves every row of the AND truth table unchanged. The permutation is a symmetry of the function.](../figures/saucy3.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
saucy3
```

Output files · `hadi.txt`

Example output

```text
Build functional dependency graph (dependency stats are below) ... Total func supps   =        2.
Total struct supps =        2.
Sat runs SAT       =        0.
…
bad nodes = 0
Runtime =     0.00 sec
```

## How it works

The result `(a b)` reflects `a ∧ b = b ∧ a`. Together with the identity permutation, this gives group size 2.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
saucy3 [-O <name>] [-F <file>] [-iosqvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-O <name>` | (optional) compute symmetries only for output given by name | — |
| `-F <file>` | print symmetry generators to file | stdout |
| `-i` | permute just the inputs (fix the outputs) | no |
| `-o` | permute just the outputs (fix the inputs) | no |
| `-s` | only look for swaps of inputs | no |
| `-q` | quiet (do not print symmetry generators) | no |
| `-v` | verbose (print the search tree) | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L116) · [`Abc_CommandSaucy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1808)

Symbols in the handler · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1889) · [`Abc_NtkOrderObjsByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1890) · [`Abc_ObjName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1897)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
