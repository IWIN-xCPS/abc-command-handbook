# `&cone`

[简体中文](../../zh/commands/gia-cone.md)

Extract cones for a range of outputs, keeping their structural input support by default. Use the smaller graph to inspect those outputs.

![Output range → Trace fanins backwards → Cone with supporting inputs · Selecting match and mux drops parity. Input k disappears because it only feeds parity.](../figures/gia-cone.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&cone -O 0 -R 2
&ps
```

Example output

```text
pilot    : i/o =      9/      2  and =      14  lev =    7 (   6.00)  mem = 0.00 MB
```

## How it works

`-O 0 -R 2` keeps `match` and `mux`. Only `parity` uses `k`, so dropping that output reduces `i/o` to `9/2`.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&cone [-ORPLWC num] [-aecvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-O num` | the index of first PO to extract | -1 |
| `-R num` | (optional) the number of outputs to extract | 1 |
| `-P num` | (optional) the partition number to extract | -1 |
| `-L num` | (optional) extract cones with higher level | 0 |
| `-W num` | (optional) extract cones falling into this window | 0 |
| `-C num` | (optional) extract cone of one node with ID equal to &lt;num> | unused |
| `-a` | toggle keeping all CIs or structral support only | structural |
| `-e` | toggle writing all outputs into individual files | no |
| `-c` | toggle performing cone extraction combinationally | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L165) · [`Abc_CommandAbc9Cone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4489)

Symbols in the handler · [`Abc_Base10Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4592) · [`Gia_ManForEachPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4593) · [`Gia_ManDupDfsCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4595) · [`Extra_FileNameGeneric`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4596) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4597)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
