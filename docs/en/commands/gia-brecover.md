# `&brecover`

[简体中文](../../zh/commands/gia-brecover.md)

Recover hierarchical boundaries in the current implementation by SAT sweeping. Load the implementation into GIA first and supply a specification with boundary buffers.

![Spec boundary buffers → SAT sweep implementation → Locate matching boundaries](../figures/gia-brecover.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read impl.aig
&brecover spec.aig
```

## How it works

With the final equivalence check disabled, a `Success` message leaves the patch equivalence unknown. Keep the original graph for independent verification. The synopsis shows `-I` and two files. This parser accepts one specification file. Check whether the current graph has been replaced even if verification fails.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&brecover [-C num] [-keovh] <spec.aig>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |
| `-C num` | the max number of conflicts at a node | 1000000 |
| `-k` | toggle using logic cones in the SAT solver | no |
| `-e` | toggle checking the equivalence of the result | yes |
| `-o` | toggle checking the equivalence of the outsides in verbose | yes |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L134) · [`Abc_CommandAbc9BRecover`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4277)

Symbols in the handler · [`Cec4_ManSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4279) · [`Cec4_ManSetParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4280) · [`Gia_ManBoundaryMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4281) · [`Cec_ManCecSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4291) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4349)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
