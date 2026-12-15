# `bm`

[简体中文](../../zh/commands/bm.md)

Check whether two networks match under port permutations.

![a∧¬b versus b∧¬a → Swap inputs a and b → Functions now match](../figures/bm.svg)

## When to use

The input-only mode `-P` triggered an assertion in this build when comparing a simple AND with an OR.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
bm -P reference.blif candidate.blif
```

## How it works

For example, `a ∧ ¬b` and `b ∧ ¬a` match after swapping two inputs. A fixed-order equivalence check gives a different result.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
bm [-P] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P` | performs P-equivalnce checking | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L114) · [`Abc_CommandBm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1618)

Symbols in the handler · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1650)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
