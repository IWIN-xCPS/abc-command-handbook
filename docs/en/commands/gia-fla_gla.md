# `&fla_gla`

[简体中文](../../zh/commands/gia-fla_gla.md)

Expand a retained-register selection into a gate abstraction map. The original register map is released.

![Retained registers → Expand to gate boundaries → Gate map replaces flop map](../figures/gia-fla_gla.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&abs_create`](gia-abs_create.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&abs_create 0
&fla_gla
&gla_derive
&ps
```

Example output

```text
pipeline : i/o =      2/      1  ff =      1  and =       1  lev =    1 (   0.50)  mem = 0.00 MB
```

## How it works

If the message claims a gate abstraction is missing, check the register map. The guard tests `vFlopClasses`, which `&abs_create` can initialize.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&fla_gla [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L110) · [`Abc_CommandAbc9Fla2Gla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2553)

Symbols in the handler · [`Gia_FlaConvertToGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2581)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&abs_create`](gia-abs_create.md) · [Glossary](../glossary.md)
