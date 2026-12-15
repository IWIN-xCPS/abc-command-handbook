# `&cfs`

[简体中文](../../zh/commands/gia-cfs.md)

Explore which signal patterns occur rarely or never during simulation.

## When to use

For a related task, see [`&sim`](gia-sim.md).

## Quick start

This entry cannot currently perform the operation.

## How it works

`-U` and `-R` describe policies for unseen and rare patterns. The parser accepts both numbers without producing comparable results.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L num` | the limit on the number of occurrences | 0 |
| `-N num` | the number of repetions of each pattern | 1 |
| `-U num` | what to do with unseen patterns | 2 |
| `-R num` | what to do with rare patterns | 2 |
| `-P num` | base2-log of ramdom flip probability | 0.000000 |
| `-r` | toggle replacing rare patterns | no |
| `-c` | toggle inserting constants | no |
| `-d` | toggle using only DAG nodes | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L127) · [`Abc_CommandAbc9Cfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3725)

Symbols in the handler · [`Extra_CommandCfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3727)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
