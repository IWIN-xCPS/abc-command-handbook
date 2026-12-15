# `sim`

[简体中文](../../zh/commands/sim.md)

Simulate random inputs for several cycles to expose a bad output quickly. A clean run still needs a formal proof.

![One possible random prefix → States reached in bug.blif → Check bad at each frame · Two consecutive high inputs are enough to find this bug. Missing such a pattern in a finite simulation cannot establish safety.](../figures/sim.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
sim -F 4
```

Example output

```text
Simulation of 4 frames with 8 words asserted output 0 in frame 2. Time =     0.00 sec
```

## How it works

The run spans four frames with eight words of parallel patterns. A hit in frame 2 means the output can fire two transitions after frame 0.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
sim [-FWT num] [-AL file] [-nmvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of frames to simulate | 32 |
| `-W num` | the number of words to simulate | 8 |
| `-T num` | approximate runtime limit in seconds | 30 |
| `-A file` | text file name with user's patterns | random simulation |
| `-L file` | the log file name | no logging |
| `-n` | toggle new vs. old implementation | old |
| `-m` | toggle miter vs. any circuit | miter |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L95) · [`Abc_CommandSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L370)

Symbols in the handler · [`Abc_NtkDarSeqSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L383) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L483)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
