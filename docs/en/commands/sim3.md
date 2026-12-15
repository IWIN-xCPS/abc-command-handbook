# `sim3`

[简体中文](../../zh/commands/sim3.md)

Simulate a sequential miter using a chosen random seed for repeatability. Multi-output mode can keep searching after finding one failure.

![Seeded simulation → Favor rare register groups → Search for more failures](../figures/sim3.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
sim3 -F 4 -N 3
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2.  Time =     0.00 sec
```

## How it works

The simulator groups registers and favors rare state combinations when picking starting points for later rounds. Use `-B` for group size and `-N` for the random seed.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
sim3 [-FWBRSNTG num] [-L file] [-advzh]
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
| `-G num` | approximate runtime gap in seconds since the last CEX | 0 |
| `-L file` | the log file name | no logging |
| `-a` | toggle solving all outputs (do not stop when one is SAT) | no |
| `-d` | toggle dropping (replacing by 0) SAT outputs | no |
| `-i` | toggle changing init state to a last rare state | no |
| `-v` | toggle printing verbose information | no |
| `-z` | toggle suppressing report about solved outputs | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L96) · [`Abc_CommandSim3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L513)

Symbols in the handler · [`Abc_NtkDarSeqSim3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L515) · [`Ssw_RarSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L521) · [`Abc_LatchSetInit1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L671) · [`Abc_NtkRestrashZero`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L673) · [`Abc_NtkDropSatOutputs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L690)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
