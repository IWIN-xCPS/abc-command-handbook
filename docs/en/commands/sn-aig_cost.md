# `@aig_cost`

[简体中文](../../zh/commands/sn-aig_cost.md)

Estimate local hashed AND counts and levels per module with extra area weights for registers and memory bits. The design stays unchanged.

![Module logic → Hash ANDs, weight state → Area estimate and depth](../figures/sn-aig_cost.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@aig_cost -a
```

## How it works

At default weights, eight flop bits cost 8 × 8 = 64 and 128 SRAM bits cost 128 × 0.5 = 64. Local levels cover only the module and cannot give the longest delay across the hierarchy.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@aig_cost [-M module | -a] [-D flop_area] [-R sram_area] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M str` | Help entry · module name or mID | current top and its reachable masters |
| `-a` | Help entry · characterize all definitions; expanded totals still use the current top | — |
| `-D num` | Help entry · positive area per flop bit | 8 |
| `-R num` | Help entry · positive area per SRAM bit | 0.5 |
| `-v` | Help entry · show each master's local costs and occurrence count | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1123) · [`Sn_CommandAigCost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L294)

Symbols in the handler · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L296) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L321) · [`Sn_CommandModuleId`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L322) · [`Sn_AigCostCompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L325) · [`Sn_AigCostPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L327)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
