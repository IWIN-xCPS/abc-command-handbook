# `&sim`

[简体中文](../../zh/commands/gia-sim.md)

Simulate a sequential miter over several random frames. Existing equivalence candidates can be refined from the results.

![Random input sequences → Simulate consecutive frames → Watch miter outputs](../figures/gia-sim.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&sim -F 4
```

Example output

```text
No bug detected after simulating 4 frames with 8 words.  Time =     0.00 sec
```

## How it works

No bug appears in four frames with eight simulation words here. Longer traces remain unexplored.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&sim [-FWNT num] [-mvh] -I <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of frames to simulate | 32 |
| `-W num` | the number of words to simulate | 8 |
| `-N num` | random number seed (1 <= num <= 1000) | 0 |
| `-T num` | approximate runtime limit in seconds | 60 |
| `-I file` | (optional) file with input patterns (one line per frame, as many as PIs) | — |
| `-m` | toggle miter vs. any circuit | circuit |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L103) · [`Abc_CommandAbc9Sim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1256)

Symbols in the handler · [`Gia_ManSimSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1261) · [`Gia_ManSimSimulatePattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1346) · [`Extra_FileNameGeneric`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1348) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1351) · [`Gia_ManSimSimulate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1358)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
