# `&gla_refine`

[简体中文](../../zh/commands/gia-gla_refine.md)

Refine the gate abstraction against the current trace.

![Current witness → Select suffix with -F → Refine gate selection](../figures/gia-gla_refine.svg)

## When to use

Choose a starting frame to investigate logic the abstraction may have omitted.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&gla_refine -F 0
```

## How it works

Use `-F` to select the first frame of the refinement suffix and `-G` to set how many extra frames to try.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&gla_refine [-FG num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | starting timeframe for suffix refinement | 0 |
| `-G num` | the number of additional timeframes to try | 0 |
| `-m` | **No effect.** Does not select a minimum cut. | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L104) · [`Abc_CommandAbc9GlaRefine`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1650)

Symbols in the handler · [`Gia_ManNewRefine`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1652)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [Glossary](../glossary.md)
