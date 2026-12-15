# `&rpm`

[简体中文](../../zh/commands/gia-rpm.md)

Check range equivalence at cuts to seek a smaller structural parameterization of the inputs before verification.

![Values reachable at a cut → Check range equivalence → Seek fewer parameters](../figures/gia-rpm.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&rpm -C 4
&ps
```

Example output

```text
interlock : i/o =      1/      1  ff =      2  and =       3  lev =    1 (   1.00)  mem = 0.00 MB
```

## How it works

If inputs affect downstream logic only through `a AND b`, its possible values are zero and one, so a single free bit can represent it. For multiple cut signals the replacement must preserve their joint range.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&rpm [-C num] [-navwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | max cut size for testing range equivalence | 16 |
| `-n` | toggle using naive reparametrization | no |
| `-a` | toggle using old algorithm | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing more verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L142) · [`Abc_CommandAbc9Rpm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L4150)

Symbols in the handler · [`Gia_ManDupReplaceCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L4152) · [`Abs_RpmPerformOld`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L4201) · [`Abs_RpmPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L4203)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
