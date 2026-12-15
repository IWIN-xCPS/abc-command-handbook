# `&abs_refine`

[简体中文](../../zh/commands/gia-abs_refine.md)

Use an abstract counterexample to identify registers to restore.

![Abstract counterexample → Find missing dependencies → Restore selected registers](../figures/gia-abs_refine.svg)

## When to use

The original graph, abstraction map and trace must correspond.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&abs_refine -M 2
```

## How it works

The option `-M 2` limits this pass to two restored registers. Save any trace you need before the command updates status and the active counterexample.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&abs_refine [-M <num>] [-tsvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M num` | the max number of flops to add (0 = not used) | 0 |
| `-t` | toggle trying four abstractions instead of one | yes |
| `-s` | toggle using the path sensitization algorithm | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L102) · [`Abc_CommandAbc9AbsRefine`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1505)

Symbols in the handler · [`Gia_ManCexAbstractionRefine`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1560)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [Glossary](../glossary.md)
