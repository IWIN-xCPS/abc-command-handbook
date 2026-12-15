# `&gla_shrink`

[简体中文](../../zh/commands/gia-gla_shrink.md)

Try to remove redundant objects from an existing gate abstraction. Check the graph and intended horizon first.

![Existing gate map → Try dropping one object → Check for redundancy](../figures/gia-gla_shrink.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&gla`](gia-gla.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&gla -F 3
&gla_shrink -F 3
```

Example output

```text
GLA finished 3 frames and produced a 1-stable abstraction.  Time =     0.03 sec
    0 : Obj =      5   Frame =     0              Time =     0.04 sec
    1 : Obj =      6   Frame =     0              Time =     0.01 sec
Tried = 2.  Removed = 0. (0.00 %)  Time =     0.04 sec
```

## How it works

The `-T` budget is in seconds per check. Shrinking can invoke several checks and take longer overall. The run tries two objects. `Removed = 0` means both remain.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&gla_shrink [-FT num] [-psbvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the maximum timeframe to check to | 0 |
| `-T num` | the timeout per call, in seconds | 0 |
| `-p` | toggle using PDR for checking | no |
| `-s` | toggle using BMC for checking | yes |
| `-b` | toggle using BDDs for checking | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L105) · [`Abc_CommandAbc9GlaShrink`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1737)

Symbols in the handler · [`Gia_ManShrinkGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1800)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&gla`](gia-gla.md) · [Glossary](../glossary.md)
