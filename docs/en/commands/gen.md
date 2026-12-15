# `gen`

[简体中文](../../zh/commands/gen.md)

Generate a regular test circuit of a chosen size, such as a ripple-carry adder, multiplier or sorting network.

![Width and circuit type → Build regular structure → Adder, multiplier or sorter](../figures/gen.svg)

## When to use

Use it to make a circuit of a chosen size for comparing optimization results.

## Quick start

```abc
gen -a -N 4 adder.blif
print_stats
```

Output files · `adder.blif`

Example output

```text
Hierarchy reader flattened 4 instances of logic boxes and left 0 black boxes.
ADD4                          : i/o =    8/    5  lat =    0  nd =    29  edge =     56  cube =    28  lev = 10
```

## How it works

Two four-bit operands need eight input wires and their largest sum, 30, takes five bits. The result `i/o = 8/5` matches this calculation.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
gen [-NAKL num] [-atsembfnrgvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of variables | 8 |
| `-A num` | the number of arguments (for adder tree) | 8 |
| `-K num` | the LUT size (to be used with switch -f) | -1 |
| `-L num` | the LUT count (to be used with switch -f) | -1 |
| `-a` | generate ripple-carry adder | no |
| `-t` | generate an adder tree | no |
| `-s` | generate a sorter | no |
| `-e` | generate a mesh | no |
| `-m` | generate a multiplier | no |
| `-b` | generate a signed Booth multiplier | no |
| `-f` | generate a LUT FPGA structure | no |
| `-n` | generate one-hotness conditions | no |
| `-r` | generate random single-output function | no |
| `-g` | generate a graph structure | no |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L72) · [`Abc_CommandGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L410)

Symbols in the handler · [`Abc_GenAdder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L431) · [`Abc_GenSorter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L432) · [`Abc_GenMesh`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L433) · [`Abc_GenMulti`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L434) · [`Abc_GenBooth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L435)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
