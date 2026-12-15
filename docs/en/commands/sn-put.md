# `@put`

[简体中文](../../zh/commands/sn-put.md)

Reinsert module logic extracted with `@blast` into the SN design. Confirm that the saved boundary still matches the current result.

![Optimized GIA → Match saved boundary → Reinsert in SN module](../figures/sn-put.svg)

## When to use

Before running the example · [`@read`](sn-read.md) → [`@blast`](sn-blast.md) → [`@status`](sn-status.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@blast -c
@status
@put
```

## How it works

The default path selects AND graph, LUT or cell insertion according to mapping data on the GIA. The `-n` option takes the library-mapped ordinary network derived from this extraction.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@put [-nvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-n` | select the checked mapped main network instead of the &-space GIA | — |
| `-v` | print reconstruction statistics | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1139) · [`Sn_CommandPut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3056)

Symbols in the handler · [`Abc_NtkFromCellMappedGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3058) · [`Abc_NtkWriteMiniMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3059) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3083) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3085) · [`Sn_ManPutNtkStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3087)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [`@status`](sn-status.md) · [Glossary](../glossary.md)
