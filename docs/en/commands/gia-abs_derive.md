# `&abs_derive`

[简体中文](../../zh/commands/gia-abs_derive.md)

Build a circuit from the register map. Omitted state bits can become free inputs, allowing additional behaviors.

![Two state bits → Keep register 1 only → One bit + one free input · When register 0 becomes a free input the abstract graph admits more behaviors. An abstract counterexample may be spurious.](../figures/gia-abs_derive.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&abs_create`](gia-abs_create.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&abs_create 1
&abs_derive
&ps
```

Example output

```text
pipeline : i/o =      2/      1  ff =      1  and =       1  lev =    1 (   0.50)  mem = 0.00 MB
```

## How it works

Retaining register 1 lowers `ff` from 2 to 1 and changes `i/o` to `2/1`. An extra input stands in for the other state bit.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&abs_derive [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L101) · [`Abc_CommandAbc9AbsDerive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1449)

Symbols in the handler · [`Gia_ManDupAbsFlops`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1482)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&abs_create`](gia-abs_create.md) · [Glossary](../glossary.md)
