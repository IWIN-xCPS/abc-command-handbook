# `%hierarchy`

[简体中文](../../zh/commands/word-hierarchy.md)

Mark a module so a later hierarchy pass can treat its instances as black boxes.

![Named module → Mark its instances → Black-box candidates](../figures/word-hierarchy.svg)

## When to use

Use it to preserve selected module boundaries while flattening the surrounding logic.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%hierarchy multiplier
```

## How it works

Marks live in the hierarchy library. The boundaries retained depend on the subsequent expansion settings.

Instances can share a module definition. Hierarchy retains their boundaries, while flattening connects internal nodes to the parent network.

## Options

```text
%hierarchy [-vh] <module_name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the top level and unresolved modules. Hierarchical names may change after flattening.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L58) · [`Abc_CommandHierarchy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L159)

Symbols in the handler · [`Wln_LibMarkHierarchy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L161) · [`Wln_AbcGetRtl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L162)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
