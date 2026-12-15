# `@map_lut`

[简体中文](../../zh/commands/sn-map_lut.md)

Run a LUT mapping script independently on each hierarchy partition. Serial mode leaves the last processed partition in the GIA workspace.

![Hierarchy partitions → Map each separately → LUTs per partition](../figures/sn-map_lut.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@map_lut
@ps
```

## How it works

Each partition runs `&resyn3` followed by `&if -m -K 6` by default. To debug one partition, use `-E part` to export the partition AIGs and stop before synthesis.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@map_lut [-M module] [-S "commands" | -F script] [-P num] [-E prefix] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | map modules reachable from this root | current top |
| `-S cmds` | ABC commands applied to each partition | &resyn3; &if -m -K 6 |
| `-F file` | read the per-partition ABC commands from a file | — |
| `-P num` | use num processes; P>1 requires pthreads and a non-Windows build | 1 |
| `-E pref` | extract partition AIGs as pref_&lt;id>_&lt;module>.aig and stop before synthesis | — |
| `-v` | print per-module mapping statistics | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1142) · [`Sn_CommandMapLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3450)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3515) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3517) · [`Sn_CommandRejectLatches`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3524) · [`Sn_SourceCommand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3528) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3536)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
