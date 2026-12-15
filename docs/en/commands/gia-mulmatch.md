# `&mulmatch`

[简体中文](../../zh/commands/gia-mulmatch.md)

Replace the graph with a reference for an unsigned square multiplier. Order the inputs as A then B, both operands and the product least significant bit first.

![A then B, low bits first → Build unsigned A × B → Replace graph with reference](../figures/gia-mulmatch.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read mul8.aig
&mulmatch
&cec mul8.aig
```

## How it works

Keep the original graph for an `&cec` comparison with the generated reference. Treating the high bit as a sign bit can change the upper product bits for negative operands.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&mulmatch [-svh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | toggle preferring a simpler arithmetic tree | no |
| `-v` | toggle printing matching statistics | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L87) · [`Abc_CommandAbc9MulMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1424)

Symbols in the handler · [`Acec_ManMulMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1437)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
