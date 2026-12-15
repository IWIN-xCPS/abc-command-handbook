# `&gla_derive`

[简体中文](../../zh/commands/gia-gla_derive.md)

Derive an abstract GIA from a gate map. Inspect the retained logic and additional free inputs with `&ps`.

![Gate abstraction map → Replace omitted logic → GIA with free inputs](../figures/gia-gla_derive.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&abs_create`](gia-abs_create.md) → [`&fla_gla`](gia-fla_gla.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&abs_create 0
&fla_gla
&gla_derive
&ps
```

Example output

```text
interlock : i/o =      2/      1  ff =      1  and =       2  lev =    1 (   1.00)  mem = 0.00 MB
```

## How it works

The interlock starts with three ANDs and two registers. The abstract graph reports `and = 2` and `ff = 1`, showing a reduction of one in each count.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&gla_derive [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L103) · [`Abc_CommandAbc9GlaDerive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1586)

Symbols in the handler · [`Gia_ManDupAbsGates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1624)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&abs_create`](gia-abs_create.md) · [`&fla_gla`](gia-fla_gla.md) · [Glossary](../glossary.md)
