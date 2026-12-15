# `&syn2`

[简体中文](../../zh/commands/gia-syn2.md)

Run AIG synthesis with a configurable delay relaxation ratio. Record baseline depth before changing the area objective.

![Baseline AIG depth → Set delay relaxation → Synthesize within depth bound](../figures/gia-syn2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&syn2
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
```

## How it works

The depth relaxation changes which area-saving structures can be considered. The result here has 20 ANDs and five levels.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&syn2 [-R num] [-akmdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-R num` | the delay relaxation ratio (num >= 0) | 20 |
| `-a` | toggles using the old algorithm | no |
| `-k` | toggles coarsening the subject graph | yes |
| `-m` | toggles cut minimization | no |
| `-d` | toggles additional delay optimization | no |
| `-v` | toggles printing verbose information | no |
| `-w` | toggles printing additional information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L133) · [`Abc_CommandAbc9Syn2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2773)

Symbols in the handler · [`If_DsdManVarNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2831) · [`Gia_ManAigSyn2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2837)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
