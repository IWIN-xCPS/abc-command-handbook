# `@map_mem`

[简体中文](../../zh/commands/sn-map_mem.md)

Map memories to UltraScale+ memory primitives. Run this before lowering arrays to registers when targeting dedicated memory resources.

![Memory arrays → Match storage resources → UltraScale+ primitives](../figures/sn-map_mem.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@map_mem -v
```

## How it works

Selecting a block such as RAMB18E2 or RAMB36E2 depends on legal port widths and read/write modes as well as capacity. Arrays with identical bit counts can require different block counts.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@map_mem [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | print mapping statistics | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1129) · [`Sn_CommandMapMem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1733)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1746) · [`Sn_CommandMapTech`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1748)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
