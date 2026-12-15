# `&abs_create`

[简体中文](../../zh/commands/gia-abs_create.md)

Mark the registers to retain by zero-based index. Separate indices with commas and use `&abs_derive` to inspect the model.

![Register indices 0,1,… → Mark selected indices → Map for &abs_derive](../figures/gia-abs_create.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&abs_create 0
&abs_derive
&ps
```

Example output

```text
pipeline : i/o =      2/      1  ff =      1  and =       1  lev =    1 (   0.50)  mem = 0.00 MB
```

## How it works

Index `0` retains the first register. Once a map exists, a second creation request cannot overwrite it.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&abs_create [-vh] <comma-separated_list_of_zero-based_flop_ids>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L100) · [`Abc_CommandAbc9AbsCreate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1377)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
