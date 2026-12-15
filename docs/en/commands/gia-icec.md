# `&icec`

[简体中文](../../zh/commands/gia-icec.md)

Check whether two circuits implement inverse mappings.

![Two candidate inverses → Compose their mappings → Check for identity](../figures/gia-icec.svg)

## When to use

Verify bit order so the composed interfaces align correctly.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&icec forward.aig inverse.aig
```

## How it works

The checker composes the two circuits and compares the recovered data bits to the original inputs. It expects any shared controls first in both input lists.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&icec [-CT num] [-axvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the max number of conflicts at a node | 1000 |
| `-T num` | approximate runtime limit in seconds | 0 |
| `-a` | toggle writing the miter | no |
| `-x` | toggle using new solver | no |
| `-v` | toggle verbose output | no |
| `-w` | toggle printing SAT solver statistics | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L121) · [`Abc_CommandAbc9ICec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3070)

Symbols in the handler · [`Cec_ManCecSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3077) · [`Abc_CommandAbc9Cec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3127) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3143) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3149) · [`Gia_ManMiterInverse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3199)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
