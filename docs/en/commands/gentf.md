# `gentf`

[简体中文](../../zh/commands/gentf.md)

Build threshold logic from input weights followed by a threshold. Set the arithmetic width with `-W`.

![Three unit weights → Count the high inputs → Compare with threshold 2 · With inputs 101, two unit weights contribute. The sum reaches 2 and the majority function outputs 1.](../figures/gentf.svg)

## When to use

Build logic that decides whether a weighted sum reaches a threshold.

## Quick start

```abc
gentf -W 3 1 1 1 2
print_stats
```

Output files · `out.blif`

Example output

```text
Generating threshold function with 3 inputs and bit-width 3.
Hierarchy reader flattened 16 instances of logic boxes and left 0 black boxes.
TF3_3                         : i/o =    3/    1  lat =    0  nd =    87  edge =    138  cube =    75  lev = 18
```

## How it works

Three unit weights precede the threshold 2. The log’s `3 inputs` counts only the operands associated with weights.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
gentf [-WK num] [-A str] [-vh] <w1> <w2> ... <wn> <thresh>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the bit-width | none |
| `-K num` | the LUT size | none |
| `-A str` | the circuit architecture | none |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L73) · [`Abc_CommandGenTF`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L628)

Symbols in the handler · [`Abc_GenThresh`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L630) · [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L732)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
