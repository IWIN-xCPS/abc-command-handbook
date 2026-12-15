# `genat`

[简体中文](../../zh/commands/genat.md)

Generate an adder tree from bit counts per column, write `out.blif` and load it as the current network.

![Input bits by weight → Add the maximum weights → Choose four output bits · For genat 3 2 1, the six inputs have weights 1, 1, 1, 2, 2 and 4. Their largest sum is 11, beyond the three-bit limit of 7.](../figures/genat.svg)

## When to use

Generate an adder tree when you know how many bits must be summed in each column.

## Quick start

```abc
genat 3 2 1
print_stats
```

Output files · `out.blif`

Example output

```text
Created 4-bit 6-input AT with 2 FAs and 1 HAs.
Hierarchy reader flattened 3 instances of logic boxes and left 0 black boxes.
AT6_4                         : i/o =    6/    4  lat =    0  nd =    21  edge =     38  cube =    21  lev = 9
```

## How it works

Column heights `3 2 1` give six inputs and maximum sum `3×1 + 2×2 + 1×4 = 11`. The reported four output bits suffice.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
genat [-dvh] <n1> <n2> ... <nn>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | toggle building dual tree | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L74) · [`Abc_CommandGenAT`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L759)

Symbols in the handler · [`Abc_GenAT`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L761) · [`Abc_GenATDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L762) · [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L793)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
