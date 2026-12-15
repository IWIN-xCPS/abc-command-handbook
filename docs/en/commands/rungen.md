# `rungen`

[简体中文](../../zh/commands/rungen.md)

Apply a script to a set of random Boolean functions. Fix seed and input size to compare flows.

![Seed and input count → Draw random functions → Apply script to each](../figures/rungen.svg)

## When to use

Use the same set of random functions to compare two scripts.

## Quick start

```abc
rungen -I 4 -R 3 -C print_stats
```

Example output

```text
Synthesizing 3 random 4-variable functions with 10 positive minterms using script "print_stats".
ex                            : i/o =    4/    1  lat =    0  nd =     1  edge =      4  cube =    10  lev = 1
ex                            : i/o =    4/    1  lat =    0  nd =     1  edge =      4  cube =    10  lev = 1
ex                            : i/o =    4/    1  lat =    0  nd =     1  edge =      4  cube =    10  lev = 1
Nodes   1 :   Functions   3   Ratio 100.00 %
Total time =     0.00 sec
```

## How it works

`-I 4` gives 16 input combinations and the default selects 10 for which the function is true. `-R 3` runs the requested script on three random functions.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
rungen [-IMRS num] [-C script] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of input variables | 10 |
| `-M <num>` | the number of positive minterms in the random function | 10 |
| `-R <num>` | the number of random functions to try | 10 |
| `-S <num>` | the random seed | 0 |
| `-C <num>` | the script to apply | provided by the user |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L70) · [`Abc_CommandRunGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L188)

Symbols in the handler · [`Acb_NtkRunGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L190)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
