# `%graft`

[简体中文](../../zh/commands/word-graft.md)

Substitute module instances in a hierarchy to compare implementations with matching interfaces.

![Module instance → Match replacement ports → New implementation](../figures/word-graft.svg)

## When to use

Check widths and port order first.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%graft old_module new_module
```

## How it works

The instance boundary determines the wires to reconnect. Match directions, widths and the elaborated interface.

Instances can share a module definition. Hierarchy retains their boundaries, while flattening connects internal nodes to the parent network.

## Options

```text
%graft [-ivh] <module1_name> <module2_name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-i` | toggle using inverse grafting | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the top level and unresolved modules. Hierarchical names may change after flattening.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L57) · [`Abc_CommandGraft`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L102)

Symbols in the handler · [`Wln_LibGraftOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L104) · [`Wln_AbcGetRtl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L105)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
