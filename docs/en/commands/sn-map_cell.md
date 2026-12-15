# `@map_cell`

[简体中文](../../zh/commands/sn-map_cell.md)

Map reachable module definitions individually with NF while preserving hierarchy, state and macro boundaries. Check the target library with `@read_lib` first.

![Reachable modules → Run NF per definition → Hierarchical cell design](../figures/sn-map_cell.svg)

## When to use

Before running the example · [`@read`](sn-read.md) → [`@read_lib`](sn-read_lib.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@read_lib cells.lib
@map_cell
```

## How it works

A child instantiated ten times needs only one definition mapped. Estimating top-level area still requires counting the cost of that implementation at every occurrence.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@map_cell [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | prints progress and mapper runtime for each definition | — |
| `-h` | Show usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1141) · [`Sn_CommandMapCell`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2975)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2988) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2989) · [`Sn_GenlibSignature`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2991) · [`Sn_MioBindingsStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2996) · [`Sn_MioBindingsFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2998)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [`@read_lib`](sn-read_lib.md) · [Glossary](../glossary.md)
