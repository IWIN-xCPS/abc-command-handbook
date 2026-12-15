# `%print`

[简体中文](../../zh/commands/word-print.md)

Inspect module and instance statistics for a loaded hierarchy.

![Loaded hierarchy → Group by module → Instance counts](../figures/word-print.svg)

## When to use

Use %ps to examine a flat word-level network.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%print
```

## How it works

Definitions and instances count different things. A module used three times can have just one definition.

Instances can share a module definition. Hierarchy retains their boundaries, while flattening connects internal nodes to the parent network.

## Options

```text
%print [-pdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-p` | toggle printing of the hierarchy | no |
| `-d` | toggle printing of the design | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the top level and unresolved modules. Hierarchical names may change after flattening.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L61) · [`Abc_CommandPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L282)

Symbols in the handler · [`Rtl_LibPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L284) · [`Rtl_LibPrintHieStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L285) · [`Rtl_LibPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L286) · [`Wln_AbcGetRtl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L287)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
