# `&sim3`

[简体中文](../../zh/commands/gia-sim3.md)

Use rarity-guided sequential simulation to explore register combinations that ordinary random vectors seldom reach.

![Favor rare states → Reach QR = 10 → Expose bad in frame 2 · Rare-state simulation finds the failing frame on bug.blif. Two successive high inputs reproduce it.](../figures/gia-sim3.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&sim3 -F 4
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2.  Time =     0.00 sec
```

## How it works

The bad output fires in frame two. Starting from 00, trace two successive high inputs through the registers.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&sim3 [-FWBRNT num] [-gvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of frames to simulate | 20 |
| `-W num` | the number of words to simulate | 50 |
| `-B num` | the number of flops in one bin | 8 |
| `-R num` | the number of simulation rounds | 0 |
| `-S num` | the number of rounds before a restart | 0 |
| `-N num` | random number seed (1 <= num <= 1000) | 0 |
| `-T num` | approximate runtime limit in seconds | 0 |
| `-G num` | Source · Set the timeout gap `TimeOutGap` | — |
| `-g` | toggle heuristic flop grouping | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L105) · [`Abc_CommandAbc9Sim3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1571)

Symbols in the handler · [`Ssw_RarSimulateGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1573) · [`Ssw_RarSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1576)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
