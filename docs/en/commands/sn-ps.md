# `@ps`

[简体中文](../../zh/commands/sn-ps.md)

Inspect SN size by module. Use `-d` for elaborated object types and widths or `-a` for physical cell counts and Liberty area.

![SN modules → Choose detail level → -d widths or -a area](../figures/sn-ps.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@ps -d
```

## How it works

Use `-M top -v` to inspect reachable instances and `-M top -d` to count elaborated objects. Reusing one definition multiple times affects the expanded counts.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@ps [-M module] [-advh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | select one module and its hierarchy | print all module definitions |
| `-a` | print physical cell counts, histogram and Liberty area (no SCL required) | — |
| `-d` | print object-type and width distribution for the elaborated hierarchy | — |
| `-v` | print the hierarchy rooted at the selected module | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1144) · [`Sn_CommandPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3672)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3712) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3714) · [`Sn_DesignHasType`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3725) · [`Sn_FormatMemory`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3728) · [`Sn_ModulePrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3743)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
