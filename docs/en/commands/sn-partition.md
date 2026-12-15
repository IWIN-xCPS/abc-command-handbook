# `@partition`

[简体中文](../../zh/commands/sn-partition.md)

Split local module workloads into acyclic blocks and verify measured area limits. Indivisible oversized modules are retained and reported.

![Local module logic → Form acyclic blocks → Check area limits](../figures/sn-partition.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@partition -A 10000
```

## How it works

Nodes in a strongly connected component can reach one another, so splitting the component would create a cycle between blocks. Use `-p -v` to see whether an indivisible group already exceeds `-A`.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@partition [-M module | -a] [-A area] [-B percent] [-P passes] [-S seed] [-J splits] [-C levels] [-D flop_area] [-R sram_area] [-pvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M str` | Help entry · module name or mID | current top and its reachable masters |
| `-a` | Help entry · examine all definitions | — |
| `-A num` | Help entry · positive local area cap | 100000 |
| `-D num` | Help entry · positive area per flop bit | 8 |
| `-R num` | Help entry · positive area per SRAM bit | 0.5 |
| `-B num` | Help entry · relative balance tolerance in percent | 10 |
| `-P num` | Help entry · FM passes per bisection, 0..1000 | 4 |
| `-S num` | Help entry · deterministic seed; zero uses fixed ready order | 1 |
| `-C num` | Help entry · optional coarsening levels, 0..16 | 0 |
| `-J num` | Help entry · maximum accepted bisections, 0..1000000 | 1024 |
| `-p` | Help entry · preview costs and indivisible groups; leave design unchanged | — |
| `-v` | Help entry · print split details, or every master in preview | — |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1124) · [`Sn_CommandPartition`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L349)

Symbols in the handler · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L351) · [`Prt_RunOptionsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L363) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L401) · [`Sn_CommandModuleId`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L402) · [`Prt_SnPartition`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L412)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
