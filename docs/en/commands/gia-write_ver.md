# `&write_ver`

[简体中文](../../zh/commands/gia-write_ver.md)

Export the current GIA as Verilog, or use `-l` to export its LUT mapping. Restoring hierarchy with `-S` requires the corresponding network in the ordinary workspace.

![Current graph or LUT cover → Select mapped logic with -l → Verilog netlist](../figures/gia-write_ver.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&write_ver -l result.v
```

Output files · `result.v`

## How it works

The example maps with `&if -K 4` and writes the LUT connections to `result.v`. The `-l` option requires a mapping. With `-S original.v` the command takes a separate path that inserts logic from the ordinary network `pNtkCur` into the source hierarchy.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&write_ver [-S <file>] [-cglvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S file` | Read the source hierarchy and insert the corresponding network from the ordinary workspace | — |
| `-c` | add clk/rst ports for seq AIGs | yes |
| `-g` | toggle output gates vs assign-statements | assigns |
| `-l` | write LUT6-based Verilog for mapped AIGs | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L97) · [`Abc_CommandAbc9WriteVer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1642)

Symbols in the handler · [`Gia_WriteVerilogInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1644) · [`Gia_WriteMappedVerilog`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1645) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1705) · [`Io_ReadNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1725) · [`Abc_NtkInsertHierarchyGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1731)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [Glossary](../glossary.md)
