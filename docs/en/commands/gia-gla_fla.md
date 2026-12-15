# `&gla_fla`

[简体中文](../../zh/commands/gia-gla_fla.md)

Convert a gate abstraction into a register selection for rebuilding the model at whole state-bit boundaries.

![Gate abstraction → Identify retained state bits → Flop map replaces gate map](../figures/gia-gla_fla.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&abs_create`](gia-abs_create.md) → [`&fla_gla`](gia-fla_gla.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&abs_create 0
&fla_gla
&gla_fla
&abs_derive
&ps
```

Example output

```text
interlock : i/o =      2/      1  ff =      1  and =       2  lev =    1 (   1.00)  mem = 0.00 MB
```

## How it works

Conversion releases the old gate map. Use `&abs_derive` next, since `&gla_derive` would now lack its required gate map.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&gla_fla [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L111) · [`Abc_CommandAbc9Gla2Fla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2604)

Symbols in the handler · [`Gia_GlaConvertToFla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2632)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&abs_create`](gia-abs_create.md) · [`&fla_gla`](gia-fla_gla.md) · [Glossary](../glossary.md)
