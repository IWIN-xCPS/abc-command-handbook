# `@write`

[简体中文](../../zh/commands/sn-write.md)

Select binary SN or Verilog-family output by suffix. Verilog output can preserve unique signal and instance names.

![SN hierarchy → Select format by suffix → Binary SN or Verilog](../figures/sn-write.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@write -n result.v
```

## How it works

To resume later with `@read`, choose `.sn`. For `.v` or `.sv` export, conflicting names may require escaping or renaming even with `-n`.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@write [-nh] <file.sn|file.v|file.sv>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-n` | preserve unique signal and instance names in Verilog; escape or safely rename collisions | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1143) · [`Sn_CommandWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3607)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3621) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3623) · [`Sn_FileHasSuffix`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3625)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
