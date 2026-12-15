# `&sim4`

[简体中文](../../zh/commands/gia-sim4.md)

Combine rarity simulation with bounded searches from reachable states. Supply a plain zero-initialized AIG without constraints or boxes.

![Zero starting state → Simulate rare states → Bounded search from there](../figures/gia-sim4.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&sim4 -T 1
```

Example output

```text
Problem "pipeline" is SATISFIABLE (solved by sim4). Time = 0.002000 sec
```

## How it works

In this log, `SATISFIABLE` means a reachable trace triggers the bad output.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&sim4 [-TFWBCMNR <num>] [-glpvsh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T <num>` | total wall-clock seconds | 60 |
| `-F <num>` | simulation frames per round | 128 |
| `-W <num>` | maximum 64-bit simulation words | 64 |
| `-B <num>` | BMC depth (0 disables BMC) | 16 |
| `-C <num>` | maximum milliseconds per BMC call | 1000 |
| `-M <num>` | estimated memory budget in MiB | 512 |
| `-N <num>` | random seed | 1 |
| `-R <num>` | maximum rounds (0 uses time limit) | 0 |
| `-g` | toggle Glucose BMC instead of CaDiCaL | no |
| `-l` | toggle gate, rare-state, and relation targets | yes |
| `-p` | toggle reusing symbolic input patterns | yes |
| `-v` | toggle reporting round progress | no |
| `-s` | toggle suppressing the final result | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L106) · [`Abc_CommandAbc9Sim4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1724)

Symbols in the handler · [`Ssw_Sim4SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1728) · [`Ssw_Sim4Perform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1780) · [`Abc_CexFreeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1788)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
