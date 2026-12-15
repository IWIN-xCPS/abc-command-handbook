# `&gla_vta`

[简体中文](../../zh/commands/gia-gla_vta.md)

Expand a shared gate map into frame-specific selections. The handler also checks the session’s frame count, so `-F` alone may be insufficient.

![One gate selection → Expand over known frames → One selection per frame · Each frame initially gets the same gate set. Later refinement can distinguish which gates each frame actually needs.](../figures/gia-gla_vta.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&gla`](gia-gla.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&gla -F 3
&gla_vta -F 3
&ps
```

Example output

```text
GLA finished 3 frames and produced a 1-stable abstraction.  Time =     0.03 sec
interlock : i/o =      1/      1  ff =      2  and =       3  lev =    1 (   1.00)  mem = 0.00 MB
Frame   Core   F0   F1   F2   F3 ...
  0 :      6    6
  1 :     12    6    6
  2 :     18    6    6    6
```

## How it works

A successful conversion replaces the gate map with frame-specific data. Use `&vta_gla` if a downstream step needs a fixed map again. The `F0`, `F1` and `F2` columns from `&ps` report the object counts in the three frames.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&gla_vta [-F num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | timeframes in the resulting variable-time-frame abstraction | -1 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L109) · [`Abc_CommandAbc9Gla2Vta`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2484)

Symbols in the handler · [`Gia_VtaConvertFromGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2529)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&gla`](gia-gla.md) · [Glossary](../glossary.md)
