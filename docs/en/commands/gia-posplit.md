# `&posplit`

[简体中文](../../zh/commands/gia-posplit.md)

Cofactor a property output on a subset of its support to check separate cases under different assignments.

![Property support → Fix selected variables → Separate property cases](../figures/gia-posplit.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read property.aig
&posplit -N 2
```

## How it works

For a single nonconstant property output, the two variables selected by `-N 2` have four possible assignments. Use `-v` to see how many cofactor outputs were produced.

Partitioning breaks a large problem into cones or blocks. Shared nodes and boundary signals determine how the pieces reconnect.

## Options

```text
&posplit [-N num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of random cofactoring variables | 5 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the mapping back to the full design. Local verification results depend on boundary assumptions.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L163) · [`Abc_CommandAbc9Posplit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4354)

Symbols in the handler · [`Aig_ManSplit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4356) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4390) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4392) · [`Gia_ManFromAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4395)

[`print_io`](print_io.md) · [`print_stats`](print_stats.md) · [`cec`](cec.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
