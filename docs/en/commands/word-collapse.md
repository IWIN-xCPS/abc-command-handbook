# `%collapse`

[简体中文](../../zh/commands/word-collapse.md)

Collapse a stored hierarchical design into an AIG.

![Module instances → Flatten hierarchy → Single AIG](../figures/word-collapse.svg)

## When to use

Select the module and keep the original hierarchy statistics for comparison.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%collapse -T top
&ps
```

## How it works

Expansion starts at a top module and follows instance connections. Two instances of one module can receive different inputs.

Instances can share a module definition. Hierarchy retains their boundaries, while flattening connects internal nodes to the parent network.

## Options

```text
%collapse [-T module] [-crvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T module` | specify the top module of the design | none |
| `-c` | toggle complementing miter outputs after collapsing | no |
| `-r` | toggle bit order reversal in the word-level IO | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the top level and unresolved modules. Hierarchical names may change after flattening.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L59) · [`Abc_CommandCollapse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L212)

Symbols in the handler · [`Rtl_LibCollapse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L214) · [`Wln_AbcGetRtl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L216) · [`Gia_ManInvertPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L257)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
