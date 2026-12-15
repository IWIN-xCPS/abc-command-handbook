# `&mlgen`

[简体中文](../../zh/commands/gia-mlgen.md)

Simulate a combinational GIA on random inputs to generate training and validation samples. Fix the seed to compare predictions across circuit revisions.

![Random input samples → Simulate combinational GIA → Training and validation sets · The three output files separate training, validation and test samples.](../figures/gia-mlgen.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&mlgen -W 1 -S 2 pilot
```

Output files · `pilot.test.pla` · `pilot.train.pla` · `pilot.valid.pla`

Example output

```text
Finished dumping files: "pilot.{train, valid, test}.pla".
```

## How it works

The prefix `pilot` produces `pilot.train.pla`, `pilot.valid.pla` and `pilot.test.pla` in one run. Use these for training, model selection and final testing respectively.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&mlgen [-WS num] [-bvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of words to simulate | 10 |
| `-S num` | the random seed for simulation data (num < 10000) | 0 |
| `-b` | toggle using binary data files | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L107) · [`Abc_CommandAbc9MLGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1826)

Symbols in the handler · [`Gia_ManDumpFiles`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1828) · [`Gia_ManDumpPlaFiles`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1829)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
