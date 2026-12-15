# `&uif`

[简体中文](../../zh/commands/gia-uif.md)

Add uninterpreted-function constraints to a hierarchical graph so identical inputs to the same black box produce consistent outputs.

![Two instances of one box → Compare input vectors → Same inputs ⇒ same outputs · Calls to the same deterministic function must agree on equal arguments. Different arguments may still give equal results.](../figures/gia-uif.svg)

## When to use

Use it when two black-box instances must agree whenever their inputs match.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&uif
```

## How it works

Calls to the same unknown function must yield the same result whenever their inputs agree.

Instances can share a module definition. Hierarchy retains their boundaries, while flattening connects internal nodes to the parent network.

## Options

```text
&uif [-bvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggle blackboxing while adding constraints | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the top level and unresolved modules. Hierarchical names may change after flattening.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L96) · [`Abc_CommandAbc9Uif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1195)

Symbols in the handler · [`Gia_ManDupUif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1197) · [`Gia_ManDupBlackBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1198)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
