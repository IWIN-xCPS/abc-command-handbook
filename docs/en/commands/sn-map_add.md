# `@map_add`

[简体中文](../../zh/commands/sn-map_add.md)

Map adders and subtractors meeting a minimum width to UltraScale+ CARRY4 chains. Narrower operations remain for other mapping passes.

![Wide add or subtract → Check minimum width → CARRY4 chain](../figures/sn-map_add.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@map_add -W 4
```

## How it works

The `-W 4` threshold tests the width of each whole adder. A wide adder can span several carry blocks, so `CARRY4 instances` can exceed the number of mapped operations.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@map_add [-W num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the minimum adder width mapped into carry chains | 3 |
| `-v` | print mapping statistics | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1132) · [`Sn_CommandMapAdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1783)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1808) · [`Sn_CommandMapTech`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1810)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
