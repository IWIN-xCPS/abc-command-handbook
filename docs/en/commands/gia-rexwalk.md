# `&rexwalk`

[简体中文](../../zh/commands/gia-rexwalk.md)

Simulate walks through a regular-expression automaton. Control steps and repetitions to inspect possible symbol paths.

![Automaton state → Follow symbol transitions → Inspect sampled walks](../figures/gia-rexwalk.svg)

## When to use

Before running the example · [`&rex2gia`](gia-rex2gia.md)

## Quick start

```abc
&rex2gia ab
&rexwalk -S 3 -R 2
```

Example output

```text
Input variable order: ab
ab!
ab!
```

## How it works

The two `ab!` lines each describe one walk. The exclamation mark records an asserted output at that step, so the expression matched upon reading b.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&rexwalk [-SR] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | the number of steps to take | 50 |
| `-R num` | the number of walks to make | 5 |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L123) · [`Abc_CommandAbc9RexWalk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2127)

Symbols in the handler · [`Gia_ManAutomWalk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2129) · [`Abc_CommandAbc9Show`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2169)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`&rex2gia`](gia-rex2gia.md) · [Glossary](../glossary.md)
