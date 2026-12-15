# `&sim_write`

[简体中文](../../zh/commands/gia-sim_write.md)

Export simulation data. Choose between inputs and outputs and select a matrix orientation for the consumer.

![Input or output samples → Optionally transpose matrix → Write vector file](../figures/gia-sim_write.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&sim_gen`](gia-sim_gen.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&sim_gen -W 1
&sim_write input.hex
```

Output files · `input.hex`

Example output

```text
Generated 64 random patterns (1 64-bit data words) for each input of the AIG.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
Written 1 words of simulation data for 10 objects into file "input.hex".
```

## How it works

The file contains one word for each of ten input objects. Check whether rows represent objects or patterns on import.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&sim_write [-otbvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-o` | toggle writing output information | no |
| `-t` | toggle transposing the simulation information | no |
| `-b` | toggle dumping in boolean vs hexadecimal notation | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L111) · [`Abc_CommandAbc9WriteSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2219)

Symbols in the handler · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2272) · [`Extra_BitMatrixTransposeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2279) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2298)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&sim_gen`](gia-sim_gen.md) · [Glossary](../glossary.md)
