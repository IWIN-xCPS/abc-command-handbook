# `@slang`

[简体中文](../../zh/commands/sn-slang.md)

Use the external sn frontend to read Verilog or SystemVerilog with an optional top module.

![Verilog / SystemVerilog → External sn frontend → SN hierarchy](../figures/sn-slang.svg)

## When to use

Check frontend availability first.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@slang -M top design.sv
```

## How it works

The option `-D WIDTH=8` passes a macro definition to the frontend. Repeat `-D` to reproduce preprocessing settings and use `-v` to inspect the invocation, top module and source files.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@slang [-M <module>] [-D <definition>] [-B <module>] [-F <file>] [-pvh] <file_name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | select the top module | — |
| `-F file` | add another Verilog/SystemVerilog input file | — |
| `-D def` | define one macro as NAME or NAME=value; may be repeated | — |
| `-B name` | import a declared module as an opaque black box; may be repeated | — |
| `-I path` | Source · Explicitly unsupported in this version | — |
| `-p` | preserve constant and unused state for positional CEC | no |
| `-v` | print the external command and frontend timing | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1120) · [`Sn_CommandSlang`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1202)

Symbols in the handler · [`Sn_ReadHdl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1273) · [`Sn_ManAlloc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1279) · [`Sn_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1280)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
