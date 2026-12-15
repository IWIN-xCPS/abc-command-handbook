# `&sim2`

[简体中文](../../zh/commands/gia-sim2.md)

Apply matching random patterns to two AIGER files to look for differences. Compare identical files as an interface control.

![Two AIGER designs → Apply identical patterns → Look for unequal responses](../figures/gia-sim2.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`write_aiger`](write_aiger.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
write_aiger orig.aig
&sim2 -R 2 orig.aig orig.aig
```

Output files · `orig.aig`

Example output

```text
Simulating 2 round with 16 machine words.
Simulation did not detect a bug.  Time =     0.00 sec
```

## How it works

Compare both sides under the same vectors. Using the same graph twice provides a simulation baseline.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&sim2 [-WRNT num] [-vh] <file1.aig> <file2.aig>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of words to simulate | 16 |
| `-R num` | the number of simulation rounds | 10 |
| `-N num` | random number seed (1 <= num <= 1000) | 1 |
| `-T num` | approximate runtime limit in seconds | 0 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L104) · [`Abc_CommandAbc9Sim2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1393)

Symbols in the handler · [`Gia_ManSimTwo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1395) · [`Abc_CommandAbc9Cec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1461) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1477) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1483) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1532)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`write_aiger`](write_aiger.md) · [Glossary](../glossary.md)
