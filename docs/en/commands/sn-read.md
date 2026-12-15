# `@read`

[简体中文](../../zh/commands/sn-read.md)

Load a binary SN design into the hierarchical workspace.

![Binary SN file → Load module definitions → SN hierarchy](../figures/sn-read.svg)

## When to use

Inspect its modules and top level before mapping individual partitions.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@check
```

## How it works

Without `-M` the last module in the file becomes the top. If several entry points are possible, choose one with `-M top` while reading and verify the `Top module` report. Use `@read -v design.sn` to print the top module name.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@read [-Mvh] <file.sn>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | select the top module | last module |
| `-v` | print verbose output | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1121) · [`Sn_CommandRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1153)

Symbols in the handler · [`Sn_ManReadBinary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1183) · [`Sn_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1186)

[`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
