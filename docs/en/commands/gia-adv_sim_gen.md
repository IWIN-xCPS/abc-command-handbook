# `&adv_sim_gen`

[简体中文](../../zh/commands/gia-adv_sim_gen.md)

Generate simulation patterns to distinguish nodes during combinational SAT sweeping. Tune rounds and words per round independently.

![Candidate node pairs → Seek distinguishing inputs → Refine candidate classes](../figures/gia-adv_sim_gen.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&adv_sim_gen -i 2 -S 4 -F patterns.txt
&ps
```

Output files · `patterns.txt`

Example output

```text
Time elapsed: 0.000000 (implication time 0.000000 - nan successful recursions - nan successful checks)
Written 8 words of simulation data for 10 objects into file "patterns.txt".
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

Two rounds of four words write eight words per input to `patterns.txt`. A success ratio of `nan` is undefined, but `Written 8 words` confirms the export.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&adv_sim_gen [-E num] [-O num] [-S num] [-i num] [-t float] [-F file] [-wvV]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-E num` | the experiment ID for different techniques | 1 |
| `-O num` | the bitwidth of the output gold | 2 |
| `-S num` | the number of words in a round for random simulation | 4 |
| `-t float` | the timeout value | 1000 |
| `-i num` | the number of rounds of random simulation | -1 |
| `-F file` | the file name to dump the generated patterns | none |
| `-w` | activates the watchlist feature | 0 |
| `-v` | verbose | 0 |
| `-V` | very verbose | 0 |
| `-h` | **Help only**. print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L115) · [`Abc_CommandAbc9AdvGenSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2586)

Symbols in the handler · [`Cec_SimGenSetParDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2588) · [`Cec_SimGenRun`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2589) · [`Abc_CommandAbc9Fraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2678)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
