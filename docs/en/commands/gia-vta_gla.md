# `&vta_gla`

[简体中文](../../zh/commands/gia-vta_gla.md)

Consolidate frame-specific gate selections into a fixed gate map for flows requiring one structure.

![Frame-specific selections → Consolidate selected gates → One shared gate map · A gate needed in just one frame now appears in the shared set. This can increase the logic retained in other frames.](../figures/gia-vta_gla.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&vta`](gia-vta.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&vta -F 3
&vta_gla
&ps
```

Example output

```text
The ratio of abstracted objects is less than 0 % in frame 1.  Time =     0.00 sec
interlock : i/o =      1/      1  ff =      2  and =       3  lev =    1 (   1.00)  mem = 0.00 MB
Gate-level abstraction:  PI = 1  PPI = 0  FF = 2 (66.67 %)  AND = 3 (75.00 %)  Obj = 6 (100.00 %)
```

## How it works

Conversion releases the frame-specific `vObjClasses`. Record per-frame choices first if you need to inspect their original timing. After conversion, `&ps` shows `Gate-level abstraction`. Its `PPI` count is the number of pseudo-primary inputs.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&vta_gla [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L108) · [`Abc_CommandAbc9Vta2Gla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2433)

Symbols in the handler · [`Gia_VtaConvertToGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2461)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&vta`](gia-vta.md) · [Glossary](../glossary.md)
