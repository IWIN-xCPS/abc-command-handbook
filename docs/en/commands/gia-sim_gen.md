# `&sim_gen`

[简体中文](../../zh/commands/gia-sim_gen.md)

Generate packed input patterns for a combinational GIA. A word holds one input's values across 64 assignments.

![64 input assignments → Pack one bit from each → One word per input · The first three sample columns show three assignments. Bit i from every input word forms assignment i.](../figures/gia-sim_gen.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&sim_gen -W 1
&sim_print
```

Example output

```text
Generated 64 random patterns (1 64-bit data words) for each input of the AIG.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
```

## How it works

One word per input supplies 64 parallel patterns. Bits at the same position across words form one assignment.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&sim_gen [-WR num] [-sdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of 64-bit words of simulation info | 4 |
| `-R num` | the rarity parameter used to define scope | -1 |
| `-s` | toggle using SAT-based improvement of available patterns | no |
| `-d` | toggle using one improvement of available patterns | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L113) · [`Abc_CommandAbc9GenSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2401)

Symbols in the handler · [`Gia_ManSimProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2403) · [`Gia_ManPatSatImprove`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2404) · [`Gia_ManPatDistImprove`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2405) · [`Gia_ManPatRareImprove`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2406) · [`Abc_Random`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2489)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
